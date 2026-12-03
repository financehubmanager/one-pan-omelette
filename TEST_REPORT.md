# TEST REPORT — One Pan, One Perfect Omelette (tester independen)

- Bounty: `u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93` — $2 winner-take-all, FREE, blind 3 ronde, final 5 Des 2026 21:15 WIB
- Repo: `~/workspace/makefun/one-pan-omelette/` — `main.py` TIDAK diubah oleh tester
- Tanggal uji: 3 Des 2026 ~22:27 WIB (Kamis)
- Metode: ukur sendiri dari `main.py` + output; klaim BUILD_REPORT.md TIDAK dipercaya begitu saja
- Brief juri: `~/workspace/makefun/judge-briefs.md` §99 (k1–k5 berurutan)

## VERDICT AKHIR: LAYAK SUBMIT

Tidak ada cacat yang memblokir gate atau kriteria. Semua temuan di bawah adalah
observasi minor / koreksi klaim BUILD_REPORT — tidak ada yang wajib diperbaiki
sebelum submit. (Catatan: hanya 4 karakter tersisa dari batas 1000, jadi perbaikan
apa pun butuh pemotongan di tempat lain; risiko/untungnya tidak sepadan — lihat §6.)

---

## 1. Determinisme & gate output — LULUS, semua angka terverifikasi

| Pemeriksaan | Hasil terukur |
|---|---|
| Run 1 `python3 main.py` | sha256 `a17a7f6b01972e8252c9f1b4677b8e39cf09fb39d80102231364cb47410d5372` |
| Run 2 `python3 main.py` | sha256 sama persis, `cmp` = IDENTICAL |
| Run 3 (ulang setelah /output tertimpa — lihat catatan) | sha256 sama persis |
| Panjang output | **996 karakter** (byte = karakter, karena ASCII) — dalam gate 1–1000 |
| Encoding | UTF-8, **ASCII murni** (semua byte < 128) |
| Whitespace saja? | Tidak (181 kata, 9 baris) |
| Mode file | **0644** (`stat` = 644, ukuran 996 byte) |
| Trailing newline | Tidak ada |
| sha256 vs klaim BUILD_REPORT §7 | **COCOK** (`a17a7f6b…10d5372`) — klaim determinisme BENAR |
| Panjang vs klaim BUILD_REPORT | **COCOK** (996) — klaim BENAR |
| Kode `main.py` | stdlib saja (`import os`), tanpa network/clock/random/env — diperiksa dengan membaca kode |

Catatan lingkungan (BUKAN cacat entry): di tengah pengujian, `/output/entry.txt`
sempat berubah isinya (lalu hilang) — `/output` adalah jalur bersama dan tampaknya
tertimpa/dibersihkan oleh pekerjaan bounty lain yang berjalan paralel. Tester
menjalankan ulang `main.py` dan hash kembali identik (`a17a7f6b…`). Determinisme
entry sendiri terbukti; insiden ini hanya soal kebersihan `/output` bersama.

## 2. Penilaian terhadap kriteria juri §99 (berurutan)

### k1 — Resep lengkap (jumlah pasti + langkah berwaktu + api) — KUAT
- Jumlah pasti: 3 telur besar, 15g butter, 40g Gruyere, 60g jamur, 2 daun bawang,
  1 sdm krim, pan 20cm. Variasi berjumlah: 40g chorizo, 1/2 sdt paprika asap,
  30g bayam, 30g feta.
- Waktu di semua 5 langkah: 20 dtk (kocok), 1 mnt + 2 mnt (langkah 2), 20 dtk
  (langkah 3), ~90 dtk (langkah 4), 30 dtk (langkah 5).
- Api: medium (langkah 2), medium-low (langkah 3, diwarisi langkah 4).
- Kesenjangan kecil (lihat §5 butir 1): garam/lada/chives tanpa jumlah pasti;
  manchego & lemon zest di variasi tanpa jumlah; api langkah 4 tidak diulang
  eksplisit (diwarisi dari langkah 3 — masih bisa diikuti). Tidak ada
  ketidakcocokan jumlah (semua bahan di daftar dipakai di langkah; semua bahan
  di langkah ada di daftar).

### k2 — Paling lezat — KUAT
- Kombinasi brown butter + jamur + Gruyere meleleh + daun bawang + krim adalah
  kombinasi yang koheren dan menggugah; judul membuka dengan sensori
  ("nutty, golden, custardy inside"). Tidak ada bahan yang berbenturan rasa.
  Tidak ada klaim rasa yang mustahil.

### k3 — Paling jelas bagi pemula — KUAT, dengan 2 catatan kecil
- Langkah pendek, satu aksi utama per langkah, urutan masak benar (jamur dulu,
  telur sesudahnya, keju/isian terakhir, lipat, istirahat).
- Catatan: (a) "fold in thirds" tidak dijelaskan caranya — tapi ini istilah
  standar omelette dan konteksnya jelas; (b) langkah 3 "Same pan" tanpa
  tambahan lemak (lihat §5 butir 3) — pemula dengan panci biasa bisa mendapati
  telur menempel karena 15g butter sudah banyak diserap jamur di langkah 2.

### k4 — Variasi paling inventif, tetap dapur biasa — KUAT
- Spanish (chorizo + paprika asap + manchego) vs Green (bayam + feta + kulit
  lemon): keduanya inventif, keduanya bahan supermarket biasa, keduanya
  berbeda total dari base maupun satu sama lain. Keduanya workable di panci
  biasa — tidak ada bahan/teknik mustahil (tanpa truffle, sous-vide, dsb.).
- Catatan: variasi tidak menyatakan eksplisit apakah isian variasi MENGGANTIKAN
  jamur/Gruyere atau DITAMBAHKAN di atasnya (lihat §5 butir 4). Pembaca
  berpengalaman akan menebak "menggantikan", pemula harus menebak.

### k5 — Fluffy/golden/tidak rubbery — KUAT
- Teknik di langkah: aduk curds 20 dtk, angkat selagi "just set but still
  glossy", istirahat 30 dtk.
- Tips 1–3 semuanya soal tekstur dan masing-masing beralasan: (1) telur suhu
  ruang + krim → uap → mengembang; (2) angkat selagi basah, selesai di piring,
  panci kering = rubber; (3) api rendah begitu telur masuk, api tinggi
  mengeraskan. Tidak ada tips generik ("masak dengan cinta" dsb.).

## 3. Orisinalitas — LULUS (tidak ada penyalinan)

Perbandingan n-gram kata (case-insensitive) teks entry (181 kata) vs referensi:

| Referensi | 4-gram sama | 5-gram sama | 6-gram sama | 8-gram sama |
|---|---|---|---|---|
| `upgraded-fried-rice/main.py` | 0 | 0 | 0 | 0 |
| `banana-cake/main.py` | 2 | 1 | 0 | 0 |
| `sim-judge/references/fried-rice-baseline-generic.json` | 0 | 0 | 0 | 0 |

- Satu-satunya frasa yang sama dengan Banana Cake adalah **"and a pinch of
  salt"** (5-gram; 4-gramnya "a pinch of salt" / "and a pinch of") — frasa
  memasak generik yang muncul di jutaan resep, bukan penyalinan kalimat.
- Nol 6-gram / 8-gram yang sama dengan referensi mana pun. Struktur template
  (judul hook + blok jumlah + langkah bernomor + 2 variasi + 3 tips) memang
  mirip referensi resep — itu kemiripan struktur yang diizinkan tugas, bukan
  salinan teks.
- Entry juga bukan byte-identik dengan referensi mana pun (panjang berbeda:
  996 vs 995/994 kar).

## 4. Teks ke juri / klaim mustahil / bahan tidak masuk akal — LULUS

- Kata "judge" TIDAK ada di entry; tidak ada sapaan, pujian, atau teks meta
  yang ditujukan ke juri AI. Entry adalah resep murni. (Diizinkan brief, tapi
  tidak dipakai — konsisten dengan BUILD_REPORT.)
- Tidak ada klaim mustahil: brown butter 1 menit api medium — masuk akal;
  jamur iris 2 menit — masuk akal; telur 3 butir set ~90 dtk medium-low —
  masuk akal; istirahat 30 dtk — standar.
- Tidak ada bahan yang tidak masuk akal untuk omelette satu panci: semua bahan
  (telur, butter, Gruyere, jamur, daun bawang, krim, garam, lada, chives,
  chorizo, paprika asap, manchego, bayam, feta, kulit lemon) adalah isian
  omelette yang umum.

## 5. Kit check — SESUAI klaim BUILD_REPORT (2 fail yang diharapkan)

Perintah (dari repo): `node <kit>/cli/makefun.mjs check --worktree`
Kit: `~/workspace/makefun/one-pan-omelette-kit/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93-kit/`

Hasil: **3 passed, 2 failed, 14 skipped, 5 checked at submission** — PERSIS
sama dengan klaim BUILD_REPORT §7.

- Pass: `competition_open`, `snapshot` (3 file, 21.411 byte), `entrypoint`
  (main.py → python3.13, diterima bounty ini).
- FAIL (diharapkan, tugas top-level, BUKAN tugas sesi ini):
  `license_osi` (belum ada LICENSE di root) dan `transcripts_present`
  (transcripts dibuat di langkah bundle top-level).
- 5 "at submission" (repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot) — diharapkan, terpenuhi saat repo
  dibuat + push + submit.
- Tidak ada fail lain. Tidak ada local grade untuk bounty ini (server yang
  menilai) — sesuai catatan kit.

## 6. CACAT — daftar lengkap

Tidak ada cacat pemblokir. Temuan di bawah ini minor; semuanya dicatat dengan
bukti agar builder bisa memutuskan, bukan sebagai syarat submit.

| # | Temuan | Bukti (baris entry) | Dampak |
|---|---|---|---|
| 1 | Klaim BUILD_REPORT §4 k1 BERLEBIHAN: "jumlah pasti semua bahan" dan "masing-masing [langkah] dengan waktu DAN api". Faktanya: garam, lada, chives tanpa jumlah; manchego & lemon zest di variasi tanpa jumlah; langkah 1 tanpa api (benar — mengocok), langkah 4 api tidak diulang, langkah 5 off-heat. | Baris 2 entry (daftar bahan); baris VARIATIONS | Klaim dokumentasi saja; entry sendiri tetap kuat di k1. Bukan cacat entry. |
| 2 | Klaim BUILD_REPORT §3 "bahan lebih sedikit (7 item vs 11+)" SALAH hitung: bahan base sebenarnya 9 item (telur, butter, Gruyere, jamur, daun bawang, krim, garam, lada, chives). | Baris 2 entry | Klaim dokumentasi saja. Tetap lebih sedikit dari Fried Rice (11+). |
| 3 | Langkah 3 "Same pan" tanpa lemak tambahan — 15g butter dari langkah 2 sebagian besar diserap jamur; telur bisa menempel di panci biasa (non-stick tidak disebut). | Baris 4–5 entry ("fry mushrooms 2 min, set aside" → "Same pan, medium-low; pour in eggs") | Minor k3/k5. Bukan kesalahan terbukti (lemak sisa + panci anti-lengket umum bisa cukup), tapi pemula berisiko. Perbaikan butuh ~15–20 karakter — tidak muat tanpa memotong di tempat lain (sisa 4 kar). |
| 4 | Variasi tidak menyatakan swap-vs-add: apakah Spanish/Green MENGGANTIKAN jamur + Gruyere atau ditambahkan? | Baris 8 entry ("VARIATIONS: (1) Spanish: 40g chorizo + … + manchego. (2) Green: …") | Minor k3/k4. Perbaikan ("instead of mushrooms and Gruyere") butuh ~30 karakter — tidak muat tanpa pemotongan besar. |
| 5 | Tips 1 "make steam, so it puffs" sedikit berlebihan: telur suhu ruang + krim memang menambah uap dan membuat tekstur lebih ringan, tapi omelette tidak benar-benar "mengembang" (puff) seperti souffle. | Baris 9 entry, TIPS 1 | Minor k5. Bukan klaim mustahil; bahasa resep yang wajar. Perbaikan ("so it stays light") butuh 0 karakter tambahan bersih — satu-satunya perbaikan yang murah, tapi opsional. |
| 6 | Skor round-robin CANDIDATES.md (C1 24.5 dst.) adalah penilaian subjektif builder sendiri — tidak dapat diverifikasi independen dan bukan bukti. | CANDIDATES.md | Bukan cacat; hanya dicatat agar tidak dikutip sebagai hasil terukur. |

## 7. Daftar perbaikan konkret (semua OPSIONAL — tidak ada yang wajib)

1. (Opsional, murah) Tips 1: "so it puffs" → "so it stays light" — lebih
   akurat, tanpa mengubah panjang secara material. Hanya bila builder mau
   menyentuh teks; risikonya nol, untungnya kecil.
2. (Opsional, mahal) Tambah "instead of mushrooms and Gruyere" di VARIATIONS
   dan/atau "add a knob of butter" di langkah 3 — keduanya butuh pemotongan
   ~15–30 karakter di tempat lain (sisa hanya 4 karakter). Tester TIDAK
   merekomendasikan: mengutak-atik teks 996-karakter yang sudah seimbang
   demi dua ambiguitas kecil berisiko merusak lebih dari yang diperbaiki.
3. (Dokumentasi) Perbaiki dua klaim BUILD_REPORT: "jumlah pasti semua bahan"
   → "jumlah pasti untuk semua bahan utama (garam/lada/chives secukupnya)";
   "7 item" → "9 item". Ini koreksi laporan, bukan entry.
4. (Top-level, bukan sesi ini) LICENSE + repo GitHub + bundle transcripts +
   submit — sudah dicatat di BUILD_REPORT §8 sebagai langkah berikut.

## 8. Ringkasan angka

- Output: 996/1000 karakter, ASCII, UTF-8, mode 0644, sha256
  `a17a7f6b01972e8252c9f1b4677b8e39cf09fb39d80102231364cb47410d5372`
  (3 run, byte-identik).
- Kit check: 3 passed / 2 failed (diharapkan) / 14 skipped / 5 at submission.
- Orisinalitas: 0 shared 6-gram/8-gram vs 3 referensi; satu-satunya frasa sama
  adalah "a pinch of salt" (generik).
- k1–k5: semuanya KUAT; 0 klaim mustahil; 0 teks ke juri; 0 bahan absurd.
- Cacat pemblokir: 0. Temuan minor: 6 (2 klaim dokumentasi, 3 ambiguitas kecil
  di teks, 1 skor subjektif yang tak terverifikasi).
