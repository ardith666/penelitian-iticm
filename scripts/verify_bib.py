#!/usr/bin/env python3
"""
verify_bib.py — Verifikasi otomatis daftar pustaka BibTeX (.bib) & sitasi LaTeX (.tex)
untuk ekosistem skill penelitian-iticm.

Fitur:
- Cek DOI live ke Crossref API (fallback OpenAlex) — mendeteksi DOI kosong/fiktif.
- Validasi kecocokan judul (fuzzy ratio >= 0.80) dan tahun terbit resmi.
- Cek duplikasi key & DOI di .bib, serta proporsi referensi 5 tahun terakhir.
- Audit silang sitasi (.tex <-> .bib): sitasi yatim, entri tak disitasi, dan duplikasi sitasi per berkas bab.

Tanpa dependensi pihak ketiga (Python 3 stdlib saja).
"""

import argparse
import difflib
import json
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


def normalize_text(s: str) -> str:
    s = re.sub(r"\\[a-zA-Z]+\{([^}]*)\}", r"\1", s)
    s = re.sub(r"[{}]", "", s)
    s = re.sub(r"[^a-z0-9\s]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def parse_bib(bib_path: pathlib.Path):
    raw = bib_path.read_text(encoding="utf-8", errors="replace")
    entries = []
    # Split on top-level @type{key,
    pattern = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.M)
    matches = list(pattern.finditer(raw))
    for idx, m in enumerate(matches):
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(raw)
        body = raw[start:end]
        entry_type = m.group(1).lower()
        key = m.group(2).strip()
        fields = {}
        # Match field = {value} or field = "value" or field = 2024
        for fm in re.finditer(
            r"(\w+)\s*=\s*(?:\{((?:[^{}]|\{[^{}]*\})*)\}|\"([^\"]*)\"|(\d{4}))",
            body,
            re.S,
        ):
            fname = fm.group(1).lower()
            fval = fm.group(2) or fm.group(3) or fm.group(4) or ""
            fields[fname] = re.sub(r"\s+", " ", fval).strip()
        entries.append({"type": entry_type, "key": key, "fields": fields})
    return entries


def fetch_crossref(doi: str, timeout: int = 12):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='/')}"
    req = urllib.request.Request(
        url, headers={"User-Agent": "penelitian-iticm-verifier/1.0 (mailto:research@iticm.ac.id)"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        msg = json.loads(r.read().decode("utf-8"))["message"]
    title = (msg.get("title") or [""])[0]
    years = set()
    for fld in ("published", "published-print", "published-online", "issued", "created"):
        dp = (msg.get(fld) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            years.add(int(dp[0][0]))
    primary_year = None
    for fld in ("published", "published-print", "issued", "published-online"):
        dp = (msg.get(fld) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            primary_year = int(dp[0][0])
            break
    return {"source": "crossref", "title": title, "primary_year": primary_year, "all_years": years}


def fetch_openalex(doi: str, timeout: int = 12):
    url = f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi, safe='/')}"
    req = urllib.request.Request(
        url, headers={"User-Agent": "penelitian-iticm-verifier/1.0 (mailto:research@iticm.ac.id)"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode("utf-8"))
    yr = data.get("publication_year")
    return {
        "source": "openalex",
        "title": data.get("title") or "",
        "primary_year": int(yr) if yr else None,
        "all_years": {int(yr)} if yr else set(),
    }


def verify_doi(doi: str):
    clean_doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi.strip(), flags=re.I)
    try:
        return fetch_crossref(clean_doi), None
    except Exception as e1:
        try:
            return fetch_openalex(clean_doi), None
        except Exception as e2:
            return None, f"Crossref: {e1} | OpenAlex: {e2}"


def scan_tex_citations(tex_target: pathlib.Path):
    tex_files = [tex_target] if tex_target.is_file() else sorted(tex_target.rglob("*.tex"))
    cite_re = re.compile(r"\\(?:cite|citep|citet|citealp|parencite|textcite)\*?(?:\[[^\]]*\])*\{([^}]+)\}")
    all_cited = set()
    per_file_dups = {}
    for tf in tex_files:
        content = tf.read_text(encoding="utf-8", errors="replace")
        # Strip comments
        content = re.sub(r"(?<!\\)%.*", "", content)
        seen = {}
        for m in cite_re.finditer(content):
            for k in m.group(1).split(","):
                k = k.strip()
                if not k:
                    continue
                all_cited.add(k)
                seen[k] = seen.get(k, 0) + 1
        dups = {k: v for k, v in seen.items() if v > 1}
        if dups:
            per_file_dups[tf.name] = dups
    return all_cited, per_file_dups


def main():
    parser = argparse.ArgumentParser(
        description="Verifikasi live DOI BibTeX & audit silang sitasi LaTeX (penelitian-iticm)."
    )
    parser.add_argument("--bib", required=True, help="Path ke berkas .bib")
    parser.add_argument("--tex", help="Path ke direktori atau berkas .tex untuk audit silang sitasi")
    parser.add_argument("--min-year", type=int, default=2022, help="Batas tahun kesegaran (default: 2022)")
    parser.add_argument("--offline", action="store_true", help="Lewati panggilan API DOI (hanya cek struktur & silang sitasi)")
    args = parser.parse_args()

    bib_path = pathlib.Path(args.bib)
    if not bib_path.exists():
        print(f"[ERROR] Berkas .bib tidak ditemukan: {bib_path}", file=sys.stderr)
        sys.exit(2)

    entries = parse_bib(bib_path)
    print(f"=== Verifikasi BibTeX: {bib_path} ({len(entries)} entri) ===")

    failures = []
    warnings = []
    seen_keys = set()
    seen_dois = {}
    recent_count = 0

    for e in entries:
        key = e["key"]
        f = e["fields"]
        if key in seen_keys:
            failures.append(f"Duplikat key BibTeX: {key}")
        seen_keys.add(key)

        doi = f.get("doi", "").strip()
        year_str = f.get("year", "").strip()
        title = f.get("title", "").strip()
        bib_year = int(year_str) if year_str.isdigit() else None
        if bib_year and bib_year >= args.min_year:
            recent_count += 1

        if not doi:
            warnings.append(f"{key}: tidak memiliki DOI ([CHECK: verifikasi manual])")
            print(f"  [WARN] {key:28s} | Tanpa DOI")
            continue

        norm_doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi, flags=re.I).lower()
        if norm_doi in seen_dois:
            failures.append(f"Duplikat DOI ({norm_doi}) pada {key} dan {seen_dois[norm_doi]}")
        seen_dois[norm_doi] = key

        if args.offline:
            print(f"  [SKIP] {key:28s} | {bib_year} | {norm_doi}")
            continue

        meta, err = verify_doi(doi)
        if err or not meta:
            failures.append(f"{key}: DOI gagal resolve ({norm_doi}) -> {err}")
            print(f"  [FAIL] {key:28s} | DOI tidak valid: {norm_doi}")
            continue

        ratio = difflib.SequenceMatcher(
            None, normalize_text(title), normalize_text(meta["title"])
        ).ratio()
        year_ok = (bib_year is None) or (bib_year == meta["primary_year"]) or (bib_year in meta["all_years"])

        status = "OK"
        notes = []
        if ratio < 0.80:
            status = "FAIL"
            failures.append(
                f"{key}: Judul tidak cocok (sim={ratio:.2f}) | bib='{title[:50]}' vs api='{meta['title'][:50]}'"
            )
            notes.append(f"title_sim={ratio:.2f}")
        if not year_ok:
            status = "FAIL"
            failures.append(f"{key}: Tahun tidak cocok (bib={bib_year} vs {meta['source']}={meta['primary_year']})")
            notes.append(f"year:{bib_year}!={meta['primary_year']}")
        elif bib_year != meta["primary_year"] and meta["primary_year"] is not None:
            warnings.append(
                f"{key}: Tahun cetak resmi {meta['primary_year']} (bib={bib_year}, masih ada di metadata online)"
            )
            notes.append(f"print_year={meta['primary_year']}")

        note_str = f" ({', '.join(notes)})" if notes else ""
        print(f"  [{status:4s}] {key:28s} | {bib_year} | sim={ratio:.2f} | {norm_doi}{note_str}")

    if entries:
        pct_recent = recent_count / len(entries) * 100
        print(f"\nKesegaran (>= {args.min_year}): {recent_count}/{len(entries)} ({pct_recent:.1f}%)")

    if args.tex:
        tex_path = pathlib.Path(args.tex)
        all_cited, per_file_dups = scan_tex_citations(tex_path)
        orphans = sorted(all_cited - seen_keys)
        uncited = sorted(seen_keys - all_cited)
        print(f"\n=== Audit Silang Sitasi LaTeX: {tex_path} ===")
        print(f"Sitasi unik di .tex: {len(all_cited)} | Entri di .bib: {len(seen_keys)}")
        if orphans:
            for o in orphans:
                failures.append(f"Sitasi yatim di .tex (tidak ada di .bib): {o}")
            print("  [FAIL] Sitasi yatim:", ", ".join(orphans))
        if uncited:
            warnings.append(f"Entri .bib belum disitasi di .tex: {', '.join(uncited)}")
            print("  [WARN] Belum disitasi:", ", ".join(uncited))
        if per_file_dups:
            for fname, dups in per_file_dups.items():
                warnings.append(f"Sitasi berulang di {fname}: {dups}")
                print(f"  [WARN] Sitasi berulang di {fname}: {dups}")
        if not orphans and not uncited and not per_file_dups:
            print("  [OK]   Semua sitasi sinkron 1:1 dan bebas pengulangan per bab.")

    print("\n=== Ringkasan ===")
    print(f"Failures: {len(failures)} | Warnings: {len(warnings)}")
    for w in warnings:
        print(f"  ! WARN: {w}")
    for fl in failures:
        print(f"  x FAIL: {fl}")

    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
