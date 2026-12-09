# LaTeX-First Multi-Output (Tectonic + Pandoc + officecli) — dependensi `penelitian-iticm`

Mode **LaTeX-first** menjadikan `.tex` + `.bib` sebagai **Single Source of Truth** untuk menghasilkan 3 format sekaligus pada Tahap 13:
1. **`.tex` + `.bib`** (sumber utama: rumus, tabel, sitasi APA/IEEE, version control).
2. **`.pdf`** (dikompilasi langsung dari `.tex` via **Tectonic**).
3. **`.docx`** (dikonversi dari `.tex` + `.bib` via **Pandoc** dengan template jurnal, lalu dipoles & divalidasi via **officecli** untuk submit ke OJS SINTA).

## Instalasi Dependensi (sekali per mesin)

### macOS (Homebrew)
```bash
brew install tectonic pandoc
tectonic --version
pandoc --version
```

### Linux / Alternatif
- **Tectonic:** `curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh` (atau paket distro / `cargo install tectonic`)
- **Pandoc:** `sudo apt install pandoc` / rilis resmi https://pandoc.org/installing.html
- **officecli:** lihat `tools/officecli.md`

> Catatan: Tectonic bersifat *self-contained* (~30 MB) dan mengunduh paket TeX yang diperlukan secara otomatis saat kompilasi pertama (membutuhkan koneksi internet pada kompilasi pertama; setelah itu tersimpan di cache lokal).

## Struktur Direktori Proyek Artikel (LaTeX-First)

```text
<proyek>/
├── knowledge/              # ROADMAP.md, HISTORY.md, tahap-00..03
├── template/               # Template resmi jurnal (.docx / .cls / .csl)
├── latex/
│   ├── main.tex            # Dokumen induk (preamble, metadata, \input{sections/...})
│   ├── references.bib      # Daftar pustaka terverifikasi (Tahap 10, sinkron Zotero/Mendeley)
│   ├── sections/           # Satu file per bab (01-pendahuluan.tex, 02-metode.tex, ...)
│   └── figures/            # Diagram vektor deterministik (.pdf/.svg/.png)
└── dist/
    ├── <slug>.pdf          # Hasil compile Tectonic
    └── <slug>.docx         # Hasil Pandoc + polish officecli (siap submit OJS)
```

## Perintah Build

### 0. Verifikasi Live DOI & Audit Silang Sitasi (Wajib setiap tambah referensi)
```bash
python3 ~/.agents/skills/penelitian-iticm/scripts/verify_bib.py \
  --bib latex/references.bib \
  --tex latex/sections \
  --min-year 2022
```
*(Menembak Crossref API + fallback OpenAlex untuk memastikan nol DOI fiktif/kosong, judul & tahun cocok, serta sitasi `.tex` ↔ `.bib` sinkron 1:1 tanpa duplikasi per bab.)*

### 1. Compile `.tex` → `.pdf` (Tectonic)
```bash
mkdir -p dist
tectonic -X compile latex/main.tex --outdir dist
```
*(Tectonic menjalankan pass BibTeX/Biber & cross-reference secara otomatis.)*

### 2. Konversi `.tex` + `.bib` → `.docx` (Pandoc + Template Jurnal)
```bash
pandoc latex/main.tex \
  --from=latex \
  --to=docx \
  --bibliography=latex/references.bib \
  --citeproc \
  --reference-doc=template/<template-jurnal>.docx \
  -o dist/<slug>.docx
```
Tambahkan `--csl=template/apa.csl` (atau `ieee.csl`) bila jurnal mewajibkan gaya sitasi spesifik agar output `.docx` identik dengan aturan Tahap 0/1.

### 3. QA & Polish `.docx` (officecli)
Setelah konversi Pandoc, lakukan penyesuaian akhir (margin, font, header/footer, tabel, *hanging indent* daftar pustaka) dan validasi:
```bash
officecli validate dist/<slug>.docx
officecli view dist/<slug>.docx issues --limit 20
```

## Sanitasi Turnitout-Humanizer
- Jalankan `Turnitout-Humanizer` pada berkas `.tex` (aman terhadap command LaTeX, formula, dan `\cite{...}`) sebelum build final, dan/atau pada `dist/<slug>.docx` sebelum submit.
- Pastikan tidak ada gambar hasil *AI image generator* bila kebijakan jurnal melarangnya (gunakan TikZ/Mermaid/SVG deterministik).
