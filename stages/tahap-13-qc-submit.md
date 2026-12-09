# Tahap 13 — Quality Control Final dan Paket Submit

## Tujuan
QC bernomor + metadata + cover letter + checklist plagiarisme. Tanpa ubah naskah diam-diam.

## Prompt siap tempel

> Hai AI, naskah artikel ilmiah ini sudah lengkap sampai terjemahan English. Sekarang lakukan QUALITY CONTROL FINAL (2 jalur) dan susun PAKET SUBMIT dalam satu kali generate. Acu `../references/evidence-contract.md`, `../references/research-coherence-article.md`, `../references/reference-verification.md` (+ `../references/verifikasi-sumber.md`), dan bila ada revisi `../references/revision-impact.md`.
> **(A) Kepatuhan** — format & aturan: patuh template/gaya jurnal Tahap 0 (struktur, batas kata, tabel/gambar bernomor+caption+dirujuk); judul/tujuan Tahap 2/Kesimpulan menjawab hal sama; tak ada klaim di Abstrak/Kesimpulan yang absen di badan; silang sitasi↔Daftar Pustaka tanpa duplikat, metadata sumber terverifikasi (yang belum: `[CHECK: verifikasi manual — ...]`).
> **(B) Koherensi riset** — rantai artikel (masalah→RQ/tujuan→metode→hasil→diskusi→kesimpulan→kontribusi): RQ terjawab, metode cocok, hasil=report-only, tafsir/klaim ≤ bukti, istilah/angka/n/ruang lingkup konsisten; bila draf direvisi, cek dampak lintas-bagian (`revision-impact`).
> **(C) Metadata naskah** — judul final, penulis+afiliasi, corresponding author+email, peran CRediT, pendanaan, konflik kepentingan, persetujuan etik (bila subjek manusia).
> **(D) Cover letter** — ringkasan 2–3 kalimat, signifikansi, kecocokan dengan jurnal target Tahap 0, deklarasi orisinalitas & persetujuan penulis, 3 suggested reviewers bila diminta.
> **(E) Cek plagiarisme & sanitasi jejak AI** — Anda tidak dapat menjalankan Turnitin/iThenticate, beri checklist: ambang kemiripan jurnal target, bagian perlu parafrase, kutipan langsung bertanda kutip+halaman, risiko self-plagiarism, rekomendasi sanitasi (zero-width/C2PA/n-gram) via [Turnitout-Humanizer](https://github.com/ardith666/Turnitout-Humanizer); jangan janjikan skor.
> **(F) Tabel/gambar** — bernomor, bercaption, dirujuk eksplisit, format sesuai template Tahap 0.
> Sampaikan hasil QC sebagai daftar temuan bernomor + tingkat keparahan (kritis/mayor/sedang/minor/saran) + status (Pass/Needs work/Not applicable/Not verifiable) dan dasar/lokasinya. JANGAN mengubah isi naskah diam-diam — setiap perbaikan wajib atas persetujuan saya.

## Gate
Daftar temuan QC (2 jalur) + metadata lengkap + cover letter + checklist plagiarisme/sanitasi; **nol temuan kritis terbuka** sebelum submit. Temuan koherensi dirujuk ke akar hulu.

## Tanya ke user
Daftar penulis + afiliasi + corresponding author; pendanaan; CoI; no etik; ambang kemiripan jurnal target; ada draf revisi sebelumnya? (untuk revision-impact).

## Jebakan
"Naskah jadi = siap submit" → wajib Tahap 13 dulu. AI-disclosure: cek kebijakan jurnal, LLM bukan co-author. Not verifiable ≠ bukti patuh/salah.
