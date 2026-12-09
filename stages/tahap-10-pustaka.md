# Tahap 10 — Daftar Pustaka

## Tujuan
Kompilasi sitasi aktual saja: dedup, alfabetis, APA 7, terverifikasi. Kelola via Zotero.

## Prompt siap tempel

> Hai AI, sekarang saya minta Anda untuk menyusun bagian Daftar Pustaka dari artikel ilmiah ini secara lengkap dalam satu kali generate. Kumpulkan SELURUH referensi yang benar-benar disitasi pada bagian Pendahuluan sampai Pembahasan, tanpa menambah sumber baru dan tanpa menghilangkan satu pun yang disitasi. Tulis setiap entri dalam APA Style edisi ke-7 (atau gaya jurnal target Tahap 0) lengkap dengan hyperlink/DOI menuju sumber open-access. Disarankan kelola dengan reference manager seperti Zotero (Mendeley Desktop sudah legacy dan tidak dikembangkan lagi). Lakukan deduplikasi (satu sumber muncul satu kali), urutkan alfabetis berdasarkan nama belakang penulis pertama, dan pastikan tahun, volume, halaman, serta DOI persis dengan sumber aslinya — ANDA WAJIB memverifikasi setiap DOI/nama/tahun/metadata karena referensi LLM sering terhalusinasi; tandai dengan "[CHECK: verifikasi manual — ...]" bila tidak dapat dikonfirmasi. Jangan sertakan sumber yang tidak disitasi di badan artikel.

## Gate
Jumlah entri = jumlah sumber unik disitasi (silang dengan Tahap 4–8) + nol entri tak-disitasi + tiap entri berstatus verified/partial/unverified/inaccessible. Verifikasi ikut `../references/verifikasi-sumber.md` (Level 1–4) + `../references/reference-verification.md` (jenis sumber, DOI resolve bila ada/tak dikarang, silang sitasi).

## Tanya ke user
Punya library Zotero/Mendeley yang bisa diekspor? Bila ya, pakai itu sebagai dasar, bukan generate dari nol.

## Jebakan
"Sitasi dari AI pasti benar" → verifikasi manual tiap DOI/metadata; LLM terkenal menghalusinasi sitasi. Cuplikan pencarian ≠ verifikasi.
