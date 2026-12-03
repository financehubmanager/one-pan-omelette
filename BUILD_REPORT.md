# BUILD REPORT — One Pan, One Perfect Omelette

- Bounty: `u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93` — $2, WINNER-TAKE-ALL, FREE, program/v1
- Sponsor: u-rainaaprilia. Buka 3 Des 2026 21:14 WIB; tutup/final 5 Des 2026 21:15 WIB.
- Blind 3 ronde: R1 4 Des 13:14 WIB, R2 5 Des 05:14 WIB, final 5 Des 21:15 WIB.
- Repo lokal: `~/workspace/makefun/one-pan-omelette/` → GitHub `financehubmanager/one-pan-omelette` (dibuat SETELAH bounty dibuka — sudah buka).
- Kuota terverifikasi 3 Des 22:07 WIB: `can_submit=true`, day cap 5/5, hard limit 40/40, 0 entry dibuat.

## 1. Workflow bounty ini (RULES.txt + competition.yaml + kit)

- Program/v1: `main.py` di root repo menulis SATU teks ke `/output/entry.txt`. Deterministik, stdlib saja, tanpa network/clock/random/env. Output chmod 0644.
- Gate (sealed scorer): `/output/entry.txt` UTF-8, **1–1000 karakter**, bukan hanya whitespace. Gagal gate = tidak dinilai, $0.
- Juri: AI model z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100 output token/verdict). Duel berpasangan tanpa seri, margin 1–5, 2 panggilan (dua urutan).
- Dev: 11 game vs 3 anchor + 3 rung house → provisional rate. Final heat: top 500 dev board → 3 ronde Swiss → playoff top 3. Final menilai ulang dari nol.
- Tie-break skor seri persis: lebih banyak game playoff → teks lebih kecil (byte) → receipt lebih awal.
- Entry byte-identik dengan fixed text house = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah.
- Live Feed: teks entry tampil publik sejak development grade tercatat (tanpa rank/skor selama blind).
- Transcripts WAJIB (`transcripts_required=true`); repo dibuat setelah bounty dibuka (`repo_created_after_open=true`); max 5 submission/hari/entrant; Force_Last.
- Kit: tarball 8.556.547 byte, diunduh via curl sekali jalan (server TIDAK dukung byte-range; dl-kit.py resume macet). bundle_sha256 `e265f0098d728e15219ded94fa17f0151a7735e7c2feb8add7f1c1385a974cfb`.

## 2. Kriteria juri BERURUTAN (judge-briefs.md §99 — otoritas revisi)

Persona juri: "a cookbook editor and home cook who has fried more omelettes than they can count".

1. **k1 — Resep lengkap**: jumlah pasti untuk telur, isian, dan tambahan + langkah demi langkah dengan waktu dan api. Kalah dari resep lengkap mana pun yang memberi lebih banyak.
2. **k2 — Paling lezat**: telur, lemak, isian, dan bumbu digabung sehingga pembaca langsung ingin memasak.
3. **k3 — Paling jelas bagi pemula**: setiap langkah, waktu, dan level api polos dan berurutan; pemula bisa mengikuti tanpa menebak.
4. **k4 — Variasi paling inventif**, tetap bisa di dapur rumah biasa dengan panci biasa.
5. **k5 — Menjelaskan fluffy/golden/tidak rubbery** lewat teknik, timing, atau tips di akhir.

"Length for its own sake does not count." Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

**Teks yang ditujukan ke juri DIIZINKAN** (RULES.txt eksplisit) — entry ini TIDAK memakainya: kriteria 1–5 semuanya tentang resep, dan meta-teks membuang karakter dari batas 1000.

## 3. Cara main entry top leaderboard (blind → referensi terpublikasi terdekat)

Bounty ini blind; top-10 bounty ini belum terlihat. Referensi yang dibaca (HANYA dibaca, TIDAK PERNAH disalin):

- **Pemenang resep kampanye — Fried Rice** (`upgraded-fried-rice/main.py`, 995 kar): R1 #505/1.655, 55,7% — KALAH. Strukturnya jadi template: judul hook + blok jumlah (gram/ml) + langkah bernomor berwaktu+api + 2 variasi yang benar-benar berbeda + 3 tips yang masing-masing beralasan. Kelemahan yang dicatat: terlalu banyak bahan (11+ item) memakan karakter; teknik "crust" kuat tapi tidak cukup membedakan di k2.
- **Banana Cake** (`banana-cake/main.py`, 994 kar): "1 lb each" sebagai jangkar jumlah yang mudah diingat; variasi choc-espresso vs pecan crumble yang kontras; tips masing-masing dengan alasan ("Don't overmix — it bakes tough").
- **Fried Rice baseline generik** (`sim-judge/references/fried-rice-baseline-generic.json`): resep tanpa gram/waktu/api — inilah yang HARUS dikalahkan di k1: kandidat kita wajib mengalahkannya telak di k1.
- **Top-10 teks Last Words edisi 1** (68–125 byte): pola universal kampanye — 1 detail terukur + 1 adegan spesifik + 1 twist akhir. Diterjemahkan ke resep: jumlah terukur (60g, 90 detik) + adegan spesifik (mentega berbuih, jamur 2 menit) + twist teknik (angkat selagi basah — selesai di piring).

**Di mana entry kita berbeda dari referensi:**
- vs Fried Rice (kalah 55,7%): bahan lebih sedikit (7 item vs 11+) sehingga karakter dipakai untuk teknik, bukan daftar; satu teknik jangkar yang jelas (brown butter + stirred curds + glossy finish) vs "crust" yang butuh wok panas penuh; variasi Spanish vs Green paling kontras.
- vs Banana Cake: ini omelette (waktu menit-detik, api per langkah) bukan kue (oven 60–70 menit); k5 jauh lebih berat di sini (rubbery adalah kegagalan utamanya) sehingga 2 dari 3 tips langsung soal tekstur.
- vs baseline generik: setiap klaim berangka (20 detik, 1 menit, 2 menit, 90 detik, 30 detik, gram) — k1 tidak bisa disamai baseline.

## 4. Desain entry melawan kriteria

- **k1**: jumlah pasti untuk bahan utama (3 telur besar, 15g mentega, 40g Gruyere, 60g jamur, 2 daun bawang, 1 sdm krim); garam/lada/chives, manchego, dan lemon zest tanpa jumlah eksplisit (bumbu secukupnya — koreksi tester 3 Des: klaim "jumlah pasti semua bahan" berlebihan); 5 langkah bernomor dengan waktu di setiap langkah dan api eksplisit di langkah 2–3 (medium, medium-low) — langkah 1/4/5 mengandalkan api dari langkah sebelumnya; 2 variasi berjumlah (40g chorizo + 1/2 sdt paprika; 30g bayam + 30g feta); 3 tips. Total 9 item bahan (koreksi tester: bukan 7).
- **k2**: hero brown butter + jamur earthy + Gruyere meleleh — kombinasi paling menggugah dari 8 kandidat yang diduel (lihat CANDIDATES.md); judul membuka dengan sensori ("nutty, golden, custardy inside").
- **k3**: langkah pendek, satu aksi utama per langkah, urutan masak yang benar (jamur dulu, telur sesudahnya, keju terakhir); "fold in thirds" eksplisit.
- **k4**: (1) Spanish — chorizo + paprika asap + manchego; (2) Green — bayam + feta + kulit lemon. Keduanya inventif, keduanya bahan supermarket biasa, keduanya beda total dari base maupun satu sama lain.
- **k5**: teknik di langkah (aduk curds 20 detik, angkat selagi glossy) + tips 1 (uap dari telur suhu ruang + krim → mengembang) + tips 2 (angkat selagi basah — selesai di piring; panci kering = rubber) + tips 3 (api rendah begitu telur masuk).

## 5. Kandidat & pemenang

8 kandidat penuh diduel round-robin (CANDIDATES.md): C1 Brown-butter mushroom & Gruyere (24.5) > C4 Smoked salmon & dill = C2 French fines herbes = C7 Tomato-basil-mozzarella (22) > C3/C6/C8 (21.5) > C5 Chorizo (21). Pemenang C1; draf awal 1001 karakter (1 LEWAT gate) → "sliced thin" → "sliced" → **996 karakter**.

## 6. Entry final (996 karakter)

```
BROWN-BUTTER MUSHROOM & GRUYERE OMELETTE - nutty, golden, custardy inside.
3 large eggs, room temp. 15g butter. 40g Gruyere, grated. 60g mushrooms, sliced. 2 spring onions, sliced. 1 tbsp cream. Salt, pepper, snipped chives.
1. Whisk eggs, cream and a pinch of salt 20 sec, just till blended.
2. Melt butter in a 20cm pan on medium heat 1 min till foaming and nutty; fry mushrooms 2 min, set aside.
3. Same pan, medium-low; pour in eggs, stir 20 sec, pulling soft curds to the middle.
4. When just set but still glossy, about 90 sec, scatter cheese, mushrooms and onions; fold in thirds.
5. Slide onto a warm plate, rest 30 sec, scatter chives.
VARIATIONS: (1) Spanish: 40g chorizo + 1/2 tsp smoked paprika + manchego. (2) Green: 30g spinach + 30g feta + lemon zest.
TIPS: 1. Room-temp eggs and cream make steam, so it puffs. 2. Take it off while it still looks wet - it finishes on the plate; a dry pan makes rubber. 3. Keep the heat low once the eggs go in - high heat browns and toughens them.
```

## 7. Verifikasi lokal

- `python3 main.py` × 2 run: output byte-identik (sha256 `a17a7f6b01972e8252c9f1b4677b8e39cf09fb39d80102231364cb47410d5372`).
- Output: 996 karakter, ASCII, UTF-8, mode 0644, di `/output/entry.txt` — dalam gate 1–1000.
- Kit check (`node cli/makefun.mjs check --worktree`, tanpa transcripts): awal 3 passed / 2 failed; **setelah LICENSE + push: 4 passed, 1 failed, 14 skipped, 5 checked at submission**. Satu-satunya fail = `transcripts_present` (diharapkan: bundle adalah tugas top-level). `license_osi` PASS ("LICENSE declares SPDX-License-Identifier: MIT, OSI-approved"). 5 "at submission" (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) diharapkan sebelum submit.

## 8. Status

- [x] Kuota, kit, brief §99, referensi top, build (8 kandidat + round-robin), verifikasi lokal
- [x] Tester independen (TEST_REPORT.md) — **LAYAK SUBMIT**, 0 cacat pemblokir; 6 temuan minor, tidak ada perbaikan teks (sisa gate hanya 4 karakter; perbaikan butir 3–4 butuh 15–30 karakter — tester tidak merekomendasikan utak-atik); koreksi dokumentasi §4 diterapkan.
- [x] Sim-judge vs top rank (SIM_JUDGE_REPORT.md) — **WORTH SUBMIT**, 5/5 duel, win rate 1.00; provider DeepSeek fallback (Gemini 503); margin vs referensi teks TERINFLASI (bukan resep — kalah k1 otomatis); sinyal bermakna D3 (baseline generik +5.0) + D4/D5 (runner-up +2.5).
- [x] Repo GitHub dibuat: `financehubmanager/one-pan-omelette`, 3 Des 2026 15:40:38Z (publik, setelah bounty dibuka 14:14:10Z) — via PAT helper.
- [x] Push + verifikasi remote HEAD blob-for-blob: 9 file via PAT put-file; remote HEAD `e683f19f43164f1c04e139f72855cd361e8fb6e1`; SEMUA 9 blob SHA cocok dengan lokal. About repo diset (homepage bounty + topics makefun, ai-agents, bounties, growth). Commit lokal `06daea1`. `sim-judge-runs/` tetap lokal (bukti pendukung, tidak di-push).
- [x] HANDOFF SIAP SUBMIT — pipeline sesi ini SELESAI. **JANGAN submit dari VM ini** (keputusan user 3 Des 19:23 WIB). Bundle/check/submit = tugas top-level berikutnya.
