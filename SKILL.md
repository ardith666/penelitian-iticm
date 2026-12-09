---
name: penelitian-iticm
description: Use when drafting an Indonesian scientific journal article section by section — pendahuluan, tinjauan pustaka, metode, hasil, pembahasan, SINTA/journal publication, target journal selection, PRISMA for SLR, QC and submission package, AMP prompts, literature-based or field research
---

# Penelitian-ITICM

## Overview
Step-by-step router for a journal-ready Indonesian article (AMP Gen.03, Tahap 0–13). Work ONE stage at a time: read only that stage's file, ask what it needs, run its prompt, pass its gate, then advance.

## When to Use
- User says: tulis artikel ilmiah, pendahuluan, tinjauan pustaka, metode, jurnal SINTA, AMP Gen.03
- Field (kualitatif/kuantitatif/mixed) or literature-based (SLR, narrative/integrative review, conceptual paper)
- NOT for: skripsi/thesis chapters, non-academic copywriting, single-paragraph paraphrase

## REQUIRED BACKGROUND & DEPENDENCIES
- **`humanizer-indonesia` (MANDATORY DEPENDENCY)**:
  Wajib diterapkan pada seluruh penulisan dan penyuntingan draf naskah ilmiah Bahasa Indonesia (Tahap 04–11: Pendahuluan, Tinjauan Pustaka, Metode, Hasil, Pembahasan, Kesimpulan, Abstrak) dengan **Preset `akademik`**.
  * Menjamin naskah mengalir alami tanpa terbaca sebagai tulisan model AI.
  * Nol em dash (`—`) dan en dash (`–`) di badan naskah.
  * Nol pola penyangkalan antisipatif (*bukan berarti*, *bukan X melainkan Y*).
  * Membuang nominalisasi berlebih dan verba ringan klise (*melakukan pengukuran* → *mengukur*, *memberikan dampak* → *berdampak*).
  * Verifikasi metrik via `metrik.py --preset akademik` sebelum naskah masuk ke Tahap 12 (English) atau Tahap 13 (QC & Submit).
- **`naskah-id`**:
  Gate penjaga kaidah EYD V, kebakuan kata KBBI, dan peristilahan akademik Indonesia pada draf awal (Tahap 04–11).
- **`Turnitout-Humanizer`**:
  Sanitasi zero-AI deterministik untuk membersihkan watermark token AI, zero-width tracking Unicode (`U+200B`, dsb), metadata C2PA, dan n-gram Turnitin pada berkas `.docx`/`.tex` (Tahap 12–13).
- **`dev-methodology`**:
  Manajemen state naskah (`knowledge/ROADMAP.md` & `HISTORY.md`).
- **`tectonic` + `pandoc` (LaTeX-first multi-output)**:
  Pipeline sumber tunggal `.tex` + `.bib` sebagai naskah utama (`tools/latex.md`): kompilasi langsung `.tex` → `.pdf` menggunakan `tectonic` (ringan, *auto-fetch* paket TeX) dan konversi `.tex` + `.bib` → `.docx` menggunakan `pandoc --citeproc --reference-doc` sebelum dipoles `officecli`.
- **`officecli`**:
  Penyusunan, pemolesan, dan validasi berkas naskah `.docx` sesuai template jurnal target (`tools/officecli.md`).

## Cara Kerja
0. Siapkan/baca `<proyek>/knowledge/` dulu (lihat "Workspace knowledge/") — sesi lanjutan mulai dari ROADMAP + HISTORY, bukan dari nol.
1. Mulai dari Tahap 0. Baca HANYA file tahap aktif di `stages/` — jangan preload sisanya.
2. Tanyakan input yang dibutuhkan tahap itu (lihat "Tanya ke user" per file). Data kosong → tandai `[NEED: ...]` + tanya ulang; belum terverifikasi → `[CHECK: ...]`. JANGAN asumsi/reka (lihat `references/evidence-contract.md`).
3. Jalankan prompt tahap itu: satu bagian = satu generate utuh, judul bab eksplisit di awal.
4. Cek gate tahap itu bersama user sebelum lanjut. Urutan default berurutan; boleh lompat hanya bila gate tahap yang dilewati sudah terpenuhi.
5. SLR → baca `references/prisma-slr.md` saat Tahap 6 dan 7.

## Workspace knowledge/
Setiap proyek artikel WAJIB punya folder `<proyek>/knowledge/` sebagai memori bersama:
1. Saat proyek baru dimulai: buat `<proyek>/knowledge/` berisi `ROADMAP.md` (semua tahap sebagai checkbox `- [ ]`/`- [x]` + artefak tiap tahap) dan `HISTORY.md` (log berjalan per tanggal).
2. Setiap selesai satu pekerjaan: centang checkbox di ROADMAP dan tambah 1 entri HISTORY (tanggal, ringkasan, file ditulis/diubah, keputusan user).
3. Setiap sesi lanjutan: baca ROADMAP + HISTORY dulu sebelum bertanya — status sudah/belum terbaca dari checkbox.

## Disiplin Bukti & Penanda
- Acu `references/evidence-contract.md`: label bukti `E/C/A/P/U`, penanda `[NEED]`/`[CHECK]` (peta `[PERLU VERIFIKASI MANUAL]` → `[CHECK: verifikasi manual — ...]`), provenance aturan (template Tahap 0 menang), larangan promosi U/P→E & larangan reka data/sumber/DOI/hasil.

## Index Tahap
| # | File | Hasil |
|---|---|---|
| 0 | `stages/tahap-00-jurnal.md` | Jurnal target + template dikunci |
| 1 | `stages/tahap-01-aturan.md` | Aturan sitasi dikunci (verbatim Notes) |
| 2 | `stages/tahap-02-desain.md` | 13 field desain + data (verbatim Notes) |
| 3 | `stages/tahap-03-struktur.md` | Struktur IMRaD+ dikunci |
| 4 | `stages/tahap-04-pendahuluan.md` | Pendahuluan 5 paragraf, min 10 kutipan |
| 5 | `stages/tahap-05-tinjauan.md` | Tinjauan pustaka 6 paragraf, min 10 kutipan |
| 6 | `stages/tahap-06-metode.md` | Metode 6 komponen, min 6 kutipan (+PRISMA bila SLR) |
| 7 | `stages/tahap-07-hasil.md` | Hasil: report only, tanpa interpretasi |
| 8 | `stages/tahap-08-pembahasan.md` | Pembahasan reverse funnel, min 10 kutipan |
| 9 | `stages/tahap-09-kesimpulan.md` | Kesimpulan ≤3 paragraf, tanpa ref baru |
| 10 | `stages/tahap-10-pustaka.md` | Daftar pustaka terverifikasi (Zotero) |
| 11 | `stages/tahap-11-abstrak.md` | Abstrak 150–250 kata + kata kunci |
| 12 | `stages/tahap-12-english.md` | Terjemahan Academic English |
| 13 | `stages/tahap-13-qc-submit.md` | QC + metadata + cover letter + cek plagiarisme |

## Aturan Global
- Template jurnal (Tahap 0) menang atas aturan Tahap 1 bila konflik — catat konfliknya eksplisit (provenance, `references/evidence-contract.md`).
- Sitasi: 5 tahun terakhir / SINTA 1-2, open-access + hyperlink, APA 7, tanpa repeat ref per bagian (atau ikuti template/gaya jurnal target bila berbeda).
- Tense: Pendahuluan present, Metode/Hasil past, Pembahasan campuran; hedging (`suggests/may/indicates`) bukan `proves`. Klaim ≤ bukti.
- Verifikasi sumber: DOI/nama/tahun/metadata wajib terkonfirmasi bila ada; tak terkonfirmasi → `[CHECK: verifikasi manual — ...]` (jangan reka). Jalankan `python3 scripts/verify_bib.py --bib latex/references.bib --tex latex/sections` setiap kali referensi baru ditambahkan serta pada Tahap 10 & 13 untuk pengecekan DOI live (Crossref/OpenAlex), kecocokan judul/tahun, dan audit silang sitasi. Acu `references/verifikasi-sumber.md` + `references/reference-verification.md`.
- LLM tidak boleh jadi co-author; cek AI-disclosure jurnal sebelum submit.
- **Pass bahasa (Tahap 04–11, wajib)**: terapkan `humanizer-indonesia` (Preset `akademik`) bersama gate `naskah-id` (EYD V/baku KBBI/istilah) + rapikan sinyal `references/ai-patterns.md` + patuhi `references/language-guard.md` (scope sempit, jaga fakta/angka/kutipan/sitasi/suara penulis/hedging sah) sebelum Tahap 12.
- Koherensi riset: jaga rantai artikel (masalah→…→kontribusi) & konsistensi silang-bagian (`references/research-coherence-article.md`), terutama Tahap 7–8 & QC Tahap 13.
- Humanizer & Turnitout pass: jalankan `humanizer-indonesia` (`scripts/metrik.py --preset akademik`) atas draf final untuk nada alami & nol AI tells. Selanjutnya gunakan [Turnitout-Humanizer](https://github.com/ardith666/Turnitout-Humanizer) untuk membersihkan watermark AI, zero-width Unicode, metadata C2PA, dan n-gram pemicu Turnitin/iThenticate pada `.docx`/`.tex`.
- Dependensi ekosistem: `humanizer-indonesia` (gaya akademik alami anti-AI Tahap 04–11 & 13), `naskah-id` (gate EYD/KBBI Tahap 04–11), `Turnitout-Humanizer` (sanitasi Turnitin/AI Tahap 12–13), `dev-methodology` (state tracking), `tectonic` + `pandoc` (`tools/latex.md` untuk pipeline LaTeX-first `.tex` → `.pdf` + `.docx`), dan `officecli` (`tools/officecli.md` untuk build/polish `.docx`).
- Dependensi build dokumen: mode **LaTeX-first** memakai `tectonic` + `pandoc` (`tools/latex.md`) dengan `.tex` + `.bib` sebagai sumber utama untuk menghasilkan `.tex`, `.pdf`, dan `.docx` sekaligus; `officecli` (`tools/officecli.md`) dipakai pada Tahap 13 untuk membangun/memoles dan memvalidasi `.docx` sesuai template jurnal target.
- Latar: Tahap 1–6 verbatim Notes ITICM/Penelitian "Aturan Promt"; Tahap 0, 7–13 lanjutan gaya sama. Pelajaran `jamditis/academic-writing`: `references/pelajaran-academic-writing.md`. Disiplin bukti/edit/audit diadaptasi dari repo `ardith666/academic-writing-skills` (MIT): `references/evidence-contract.md`, `ai-patterns.md`, `language-guard.md`, `reference-verification.md`, `research-coherence-article.md`, `revision-impact.md`. Verifikasi sumber + IEEE: `references/verifikasi-sumber.md`, `references/format-ieee.md`. Verifikasi ikut protokol `references/verifikasi-sumber.md` (Level 1–2 semua, Level 3–4 untuk klaim sentral).
