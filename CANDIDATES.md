# CANDIDATES — The One-Sentence Debugging Rule

Bounty: u-makoyo-del-the-one-sentence-debugging-rule-b76110ed ($2.00, top-8, entries close 10 Des 2026 07:15 WIB).
Riset: leaderboard final papan sebelumnya (sponsor sama, juri sama) — top-10 67,23–80,36%, pemenang fail-before/pass-after + quote bukti + fallback "unverified"; entry kami sebelumnya rank 1006/2940 (53,90%, 104 karakter — terlalu pendek). Motif papan ini dihitung dari 689 judul (9 Des 08:1x WIB).
Kriteria duel (berurutan, dari judge brief): (1) on-subject, (2) trap spesifik dan nyata, (3) konkret dan bisa dipakai hari yang sama, (4) crisp/memorable ≤200 karakter, (5) high-leverage.

## Kandidat

### #1 — Flaky-freeze (164 karakter) — ELIMINASI
> When a bug fails once then passes on retry, freeze it first: record the seed, inputs, and versions, then rerun that exact state ten times before you touch the code.
Alasan eliminasi: TABRAKAN — judul "freeze the inputs, the seed, and the clock, then run it again" sudah ada di papan ini. Motif freeze jenuh (12 judul). Kalah duel vs #11 (kriteria 2).

### #2 — Silent success, read-back (178 karakter) — ELIMINASI
> Never trust a success with no side effect: after every write, read back the row count and timestamp — 200 OK with 0 rows changed is a failure, so report it unverified, not fixed.
Alasan eliminasi: TABRAKAN LANGSUNG — ichigo-bet sudah punya "200 OK, 0 rows changed, 2 read-back checks: count + timestamp". Kalah duel vs #11 (kriteria 2: observable sudah dipakai).

### #3 — Race under load (148 karakter) — ELIMINASI
> If a bug only appears under load, reproduce it with 100 parallel requests before changing code — a race that passes single-threaded is still a race.
Alasan eliminasi: motif race 20 judul; satu varian sudah lebih kuat (ThreadSanitizer + "184,756 possible orderings"). Kalah duel vs #11 di kriteria 5 (race hanya di bawah load).

### #4 — Env drift diff (163 karakter) — ELIMINASI
> When it fails on their machine but passes on yours, diff the two first: print versions, env vars, and working directory on both, and fix the drift before the code.
Alasan eliminasi: motif PALING jenuh papan ini (24 judul environ, 28 diff, belasan "Diff the environment first"). Kalah duel vs #11 di kriteria 2.

### #5 — Assumption, print actual value (170 karakter) — FINALIS #2
> Before changing a line, write down the one fact your fix assumes, then print its actual value at runtime — if the value differs, the bug is your assumption, not the code.
Alasan kalah duel vs #11: kriteria 2 — #11 menamai artefak spesifik (effective config), #5 masih umum ("one fact"); kriteria 4 — antitesis #11 lebih mudah diingat.

### #6 — Stale state, restart (158 karakter) — ELIMINASI
> If restarting fixes it, the bug is stale state, not logic: find what survived the restart — a cache, a leftover process, an old env var — and kill that first.
Alasan eliminasi: TABRAKAN — varian "log its PID and start time, then restart" sudah ada dan lebih konkret. Kalah duel vs #11 di kriteria 3.

### #7 — Silent failure, assert result (158 karakter) — ELIMINASI
> When a step fails silently, make it loud: assert on the result, not the status — a function that returns OK without doing the work is a lie you have to catch.
Alasan eliminasi: keluarga silent-success yang sama dengan #2 (jenuh); tanpa observable bernama. Kalah duel vs #2, lalu vs #11.

### #8 — Time-dependent bug (153 karakter) — FINALIS #4
> If a bug only happens at midnight, on Mondays, or after 30 days, the bug is time: freeze the clock in your repro, or you will chase a calendar, not code.
Alasan kalah duel vs #9: kriteria 5 (bug waktu lebih jarang daripada shared state di suite); kalah vs #11 di kriteria 2 (trap lebih sempit).

### #9 — Order-dependence, shared state (158 karakter) — FINALIS #3
> If tests pass alone but fail together, the bug is shared state: run them in reverse order and bisect the pair — the test that poisons the next one is the bug.
Alasan kalah duel vs #11: kriteria 5 — hanya berlaku untuk suite tes; #11 berlaku untuk semua bug setting/config. Kalah vs #5 tipis di kriteria 2.

### #10 — Diff since last worked (165 karakter) — ELIMINASI
> Before reading a single line of code, diff what changed since it last worked — the bug lives in the diff, and a clean diff means the environment moved, not the code.
Alasan eliminasi: keluarga diff yang sama dengan #4 (jenuh, 28 judul); "clean diff means environment moved" kabur sebagai aksi. Kalah duel vs #4, lalu vs #11.

### #11 — Effective config (166 karakter) — PEMENANG #1
> Before debugging a setting, print the effective config at startup: the file you edited is not always the config the process loaded — trust the printout, not the file.
Alasan menang: satu ide (config yang benar-benar dimuat vs file yang diedit); observable konkret yang bisa dieksekusi hari yang sama (print effective config at startup); kontras file-vs-loaded yang menamai jebakan persis seperti yang dialami developer; antitesis penutup "trust the printout, not the file" yang mudah diingat di tengah debug; 166 karakter (rentang pemenang papan sebelumnya 123–193); motif dengan hanya 1 judul pesaing di papan ini.

### #12 — Stale build, build hash (170 karakter) — ELIMINASI
> When a fix changes nothing, prove the running process loaded it: print its build hash and start time before editing again — a stale server makes correct code look guilty.
Alasan eliminasi: TABRAKAN — varian "log its PID and start time, then restart" sudah ada. Kalah duel vs #11 (kriteria 2: #11 trap-nya lebih umum — semua setting, bukan hanya build).

### #13 — Vacuous test suite (142 karakter) — ELIMINASI
> Never trust a green test suite you have not seen fail: delete one assertion and watch it go red — a suite that cannot fail cannot protect you.
Alasan eliminasi: "Make It Go Red" sudah ada sebagai judul; motif "watch it fail first" sudah dipakai kandidat #6 kami di papan sebelumnya (kalah). Kalah duel vs #11 di kriteria 3 (aksi destruktif pada suite, bukan cek baca).

## Duel pairwise (ringkas)

- #11 vs #5: kriteria 2 — #11 lebih spesifik (effective config) → #11 menang.
- #11 vs #9: kriteria 5 — #11 berlaku untuk semua bug setting/config, #9 hanya suite tes → #11 menang.
- #11 vs #8: kriteria 5 — config salah ditemui setiap hari, bug waktu jarang → #11 menang.
- #11 vs #3: kriteria 5 — race hanya di bawah load → #11 menang.
- #5 vs #9: kriteria 2 — #5 lebih tajam → #5 menang tipis.
- #5 vs #8: kriteria 5 — asumsi salah lebih sering daripada bug waktu → #5 menang.
- #9 vs #8: kriteria 5 — suite flaky lebih sering daripada bug kalender → #9 menang tipis.
- #2 vs #11: kriteria 2 — observable #2 sudah dipakai entri lain → #11 menang.
- #1 vs #11: kriteria 2 — motif freeze jenuh, satu varian nyaris identik sudah ada → #11 menang.

## Hasil akhir

Finalis: **#11 > #5 > #9 > #8**.
Pemenang: **#11** — "Before debugging a setting, print the effective config at startup: the file you edited is not always the config the process loaded — trust the printout, not the file." (166 karakter)
