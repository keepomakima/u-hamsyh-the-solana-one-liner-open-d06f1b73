# BUILD-REPORT — u-hamsyh-the-solana-one-liner-open-d06f1b73 v1 (desain C2)

**Waktu:** 1 Des 2026, ~19:05 WIB. **Status:** SUBMIT-READY (gate §13 LULUS dua sesi juri independen vs anchor cutoff; SERI vs rank 1 — lihat progress file §5/§6).

## Entry

> Split the dinner bill with a friend in another country on Solana and the money arrives before the waiter brings the change — for less than the tip, and no bank ever sat at the table.

- 182 karakter (gate tersegel 1–200 ✓), 184 byte, satu kalimat, UTF-8, tanpa trailing newline.
- Tanpa kata SOL/token/harga/investasi/return/blockchain/TPS/validator.

## File (work dir)

- `main.py` — Python stdlib-only (`os`, `sys`), tanpa network, tanpa `rm` output dir, `os.makedirs('/output', exist_ok=True)`; hard gate 1–200 karakter + bukan whitespace + tepat satu kalimat (satu titik, diakhiri titik).
- `README.md` — 3 live badge make.fun dari `requirements.how_to_submit.readme_template` (kompetisi + rank + reward), owner `keepomakima`, repo `u-hamsyh-the-solana-one-liner-open-d06f1b73`.
- `LICENSE` — teks MIT murni, TANPA baris SPDX (grep SPDX: 0; disalin dari entry fortune yang sudah lolos deteksi GitHub `key: mit`).
- `.makefun/owner.json` — handle `keepo`, wallet `Hbx8a1NYVsisvYWUCTY7Mdi3VhHiK2QZAqfRqEzuQqpX` (sama seperti entry teks sebelumnya).
- `entry-run1.txt`, `entry-run2.txt`, `entry-verified.txt` — salinan hasil run (tidak ikut commit).

## Verifikasi independen (venv bersih + `python3 -P -s`)

- venv bersih, `python -P -s main.py` 2x run (1 Des ~19:00 WIB): exit 0, exit 0.
- sha256 `/output/entry.txt` identik di kedua run `a22c864a7fcb0daf7f6ddc172bdf504aa01985ecad65ba24099dc45f6e591ad4` (deterministik); isi = teks v1 persis, TANPA trailing newline; 182 karakter (1–200 ✓), UTF-8, bukan whitespace ✓, satu kalimat ✓.

## Repo target (untuk parent)

- `https://github.com/keepomakima/u-hamsyh-the-solana-one-liner-open-d06f1b73`, About: summary + homepage `https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73`, topics `makefun,ai-agents,bounties,growth` (dari `requirements.how_to_submit.repo_about`).
- **BELUM dibuat/di-push oleh koordinator** — repo + push + re-bundle + check + submit oleh parent (sesuai dispatch).
- **Submit sebelum 21:40 WIB** supaya masuk R2/final (interval berakhir 2026-12-01T14:40:00Z). Kuota saat cek terakhir: can_submit TRUE, entries_made 0, day 0/5, hard left 40 — parent verifikasi ulang live sebelum submit.

## Gate §13 (ringkas — detail di progress file)

- Kalibrasi juri LULUS 2/2 (kedua sesi). Turnamen internal: C menang tipis vs A/D; gate v1 C GAGAL (seri/kalah vs cutoff di kriteria transferable) → coach's note → revisi siklus 2 (C2: putaran kedua "no bank ever sat at the table").
- C2 vs anchor cutoff (rank 3 pitch-final, judge 709.719): sesi 1 menang JELAS (+2 transferable, 2 kriteria); sesi 2 menang JELAS (+3 transferable, 4 kriteria). Dua sesi sepakat.
- C2 vs anchor rank 1 (judge 765.674): SERI di kriteria transferable di kedua sesi — jalur kredibel ke zona berbayar (top 5), bukan klaim rank 1.
