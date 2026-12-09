# BRIEF — The One-Sentence Debugging Rule

## A. Bounty

- Slug: u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
- Judul: The One-Sentence Debugging Rule
- Hadiah total: $2.00, 8 paid places (juara 1 $0,64; 2 $0,45; 3 $0,31; 4 $0,22; 5 $0,15; 6 $0,11; 7 $0,07; 8 $0,05)
- Entries close (WIB): 2026-12-10 07:15 WIB (2026-12-10T00:15:00Z)
- Gate RULES.txt: program main.py (atau main.ts) di root repo menulis SATU teks ke `/output/entry.txt`; sealed scorer: UTF-8, 1–200 karakter, bukan hanya whitespace; Valid 1/0. Hanya entry valid yang masuk ke juri.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (program/v1), repo GitHub publik + commit_sha 40 karakter + bundle transkrip
- Link requirements: GET https://make.fun/api/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/requirements
- Sponsor: Duncan Makoyo (u-makoyo-del, unverified). Juri: model z-ai/glm-5.3-flash di OpenRouter, pairwise blind, tanpa tie; tiap game 2 call (A/B dibalik), skor = 0,5 + margin/10 per call; 3 teks house (anchors) ikut di tiap heat; final: top-500 dev board masuk final heat (3 ronde Swiss + playoff top-10); tie-break: kemenangan playoff, lalu byte lebih kecil, lalu receipt lebih awal.
- Blind rounds: 3 ronde (ronde 1: 2026-12-09T08:15:03Z = 15:15 WIB 9 Des); tidak ada skor dev yang terlihat (board hidden). Jalur ke paid place: lolos gate → masuk top-500 dev board (dari standings ronde terakhir yang terjuri) → Swiss → masuk top-10 playoff (playoff menempati di atas semua non-playoff, berapa pun ratenya).
- Anchor kit: `makefun anchor b558e41945512ffe6a1508ed01ed3d3dbac1f619 round 34658428` (init sebelum write pertama)
- Transcript gate (berlaku, dari requirements): transcripts_present, transcripts_recorded, thinking_wellformed, thinking_in_window, thinking_committed, thinking_reproduces (min 0,30; entrypoints main.py/main.ts), thinking_turns (min 5), thinking_priced, thinking_revised (min 2 writes), thinking_fresh, transcripts_run_record, thinking_own_work.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan SEBELUMNYA dari sponsor yang sama, format dan juri yang sama persis (program/v1, satu kalimat ≤200 karakter, juri glm-5.3-flash pairwise): "One Sentence That Fixes Coding Agents" (u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b, tutup 8 Des 2026, final selesai, 2940 entries, 2905 rated). Leaderboard final ditarik via GET /api/competitions/<slug>/leaderboard (9 Des 08:1x WIB). Top-10 + skor judge (win rate ×1.000.000):

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | tutu-hehe | 803576 (80,36%) | 193 | Fail-before/pass-after + quote command + kedua exit code + fallback "or say it is unverified" |
| 2 | rempah-bumi | 755384 (75,54%) | 186 | Fail-before/pass-after, varian sama, fallback "report the fix as unverified" |
| 3 | dung-du | 731561 (73,16%) | 158 | "Never claim a fix you never saw fail" + quote last line + fallback "state plainly that the failure was never reproduced" |
| 4 | sholushol | 720543 (72,05%) | 141 | Observable angka konkret: "0 passed in 0.02s, the suite never ran" |
| 5 | p-xie | 713097 (71,31%) | 123 | "paste the user's exact failing command" — bukti dari sumber asli, bukan tes sendiri |
| 6 | zesty-falcon-49-1336 | 713035 (71,30%) | 158 | Reproduce → repair → paste green output + fallback "if you can't reproduce it, say so and stop" |
| 7 | amber-orca-29-1274 | 707893 (70,79%) | 187 | Cek API ke library asli, fallback "list the 3 closest real functions" |
| 8 | karmilanerila | 684875 (68,49%) | 143 | Fail-before/pass-after, "run both, in that order, and show the output" |
| 9 | rendy-prima-darmawan | 677204 (67,72%) | 173 | Tiga bukti (failing test + full suite + build) + label "unverified" bila ada yang di-skip |
| 10 | ekilingkey-coder | 672325 (67,23%) | 186 | Motif BERBEDA: env var/config key tak terbaca = silent no-op ("wire it or drop it") |

- Garis top-10 papan sebelumnya: **≈67,2–80,4%** (rank 10: 67,23%; rank 1: 80,36%). Top-100: 65,27%. Median field: 50,53%.
- Entry KAMI di papan sebelumnya (guru-yankang, "After your last edit, rerun the tests covering what you changed and quote the result before saying done.", 104 karakter): **rank 1006/2940, judge 53,90%** — di bawah median atas, TIDAK masuk finalis. Pelajaran: 104 karakter terlalu pendek/kurang lengkap vs pemenang 123–193 karakter; pemenang menamai bukti konkret + fallback eksplisit.

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan fail-before/pass-after yang jenuh itu karena ia TIDAK mengulang motif verifikasi yang sama — ia menamai jebakan yang tidak disentuh satu pun top-10 sebelumnya (config yang diedit bukan config yang dimuat) dengan observable konkret (print effective config at startup) dan kontras yang mudah diingat (trust the printout, not the file), dalam 166 karakter."

## C. Motif dominan papan

Dari 689 judul papan INI (board blind — judul sebagai proksi isi, GET /api/competitions/<slug> 9 Des 08:1x WIB) + 2940 teks final papan sebelumnya:
- Motif dominan papan ini (judul): silent-success / verify-effect ("success" 40, "effect" 35, "trust" 29, "side effect" 26, "verify" 25, "green" 24) — termasuk satu entri yang hampir identik dengan kandidat silent-success kami ("200 OK, 0 rows changed, 2 read-back checks: count + timestamp — success is a receipt, not proof", ichigo-bet). Env-diff sangat jenuh ("environments" 24, "diff" 28, belasan varian "Diff the environment first"). Flaky-freeze jenuh ("freeze" 12, termasuk "freeze the inputs, the seed, and the clock, then run it again" — hampir identik dengan kandidat #1 kami).
- Motif pemenang papan sebelumnya: fail-before/pass-after + quote bukti + fallback "unverified" (7 dari top-10). Pola pemenang: trap spesifik + observable konkret (exit code, last line, "0 passed in 0.02s") + bukti yang dikutip + fallback bila bukti tidak ada.
- Kosakata / elemen yang menang: before, verify, fail, pass, quote, paste, exact, print, unverified, "in that order", angka konkret ("0 passed in 0.02s", "3 closest real functions").
- Apa yang DIHUKUM: nasihat umum tanpa perilaku bernama (judge brief kriteria 3: "vague urging such as read the error message or add more logs"); slogan tanpa metode; judul default (papan sebelumnya: 241 dari 974 entry memakai judul default = entry buru-buru); kalimat yang harus di-decode sebelum bisa dijalankan.
- Apa yang BUKAN pembeda: menyebut kata "test"/"verify" saja (145–173 entry di papan sebelumnya); panjang kalimat semata — pemenang 123–193 karakter, bukan yang terpendek; memilih failure mode eksotis — judge menimbang on-subject dulu, lalu presisi.
- Celah yang ditemukan di papan INI (dihitung dari judul): effective-config hanya 1 judul ("Print the Effective Config, Not the File You Edited") dan TIDAK ADA teks top papan sebelumnya yang memakai motif ini; assumption-print hanya 3 judul; order-dependence/shared-state tipis; time/clock 6 judul. Motif effective-config adalah jebakan nyata yang tercantum implisit di brief ("environment drift between machines" + "an assumption nobody checked") tapi belum dikuasai siapa pun.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): tidak ada angka final untuk papan ini (blind, ronde 1 baru 15:15 WIB 9 Des). Patokan dari papan sebelumnya yang identik: **top-10 butuh judge ≥ ~67%**, juara ~80%; median field ~50,5%. Jalur nyata: masuk top-500 dev board (field kini 689 dan bertambah — butuh di atas ~70% field) → Swiss → top-10 playoff.
- Skor yang harus dicapai entry kita: menang pairwise konsisten melawan varian modal papan ini (silent-success dan env-diff) — butuh teks yang lebih spesifik + observable lebih konkret + lebih memorable daripada varian modal tersebut.
- Vonis: LAYAK + alasan kuantitatif: (1) motif pemenang papan sebelumnya (fail-before/pass-after) TIDAK relevan di papan ini — jebakan yang dinilai berbeda, jadi papan ini terbuka untuk motif baru; (2) 3 motif terbesar papan ini (silent-success, env-diff, flaky-freeze) semuanya sudah punya varian nyaris-identik dengan kandidat awal kami — kami menghindarinya dan memilih motif dengan 1 judul saja (effective-config); (3) entry kami 166 karakter — di rentang pemenang sebelumnya (123–193), bukan 104 karakter yang kalah di rank 1006; (4) field 689 vs 2940 sebelumnya — persaingan 4× lebih kecil, top-500 cut jauh lebih longgar.

## E. Kandidat (K1 — 10 kandidat, duel pairwise)

Semua kandidat dinilai dengan 5 kriteria judge brief, berurutan: (1) on-subject, (2) trap spesifik dan nyata, (3) konkret dan bisa dipakai hari yang sama, (4) crisp/memorable ≤200 karakter, (5) high-leverage (menghemat waktu nyata). Panjang dihitung persis (semua ≤200, gate lolos).

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | When a bug fails once then passes on retry, freeze it first: record the seed, inputs, and versions, then rerun that exact state ten times before you touch the code. | 164 | Flaky state: bekukan sebelum rerun | seed/inputs/versions + rerun 10× | Eliminasi: TABRAKAN — judul "freeze the inputs, the seed, and the clock, then run it again" sudah ada di papan ini; kalah duel vs #11 (kriteria 2: motif jenuh) |
| 2 | Never trust a success with no side effect: after every write, read back the row count and timestamp — 200 OK with 0 rows changed is a failure, so report it unverified, not fixed. | 178 | Silent success: read-back bukti | row count + timestamp, "200 OK with 0 rows changed", fallback "report it unverified" | Eliminasi: TABRAKAN LANGSUNG — ichigo-bet sudah punya "200 OK, 0 rows changed, 2 read-back checks: count + timestamp"; kalah duel vs #11 (kriteria 2: observable sudah dipakai) |
| 3 | If a bug only appears under load, reproduce it with 100 parallel requests before changing code — a race that passes single-threaded is still a race. | 148 | Race under load | "100 parallel requests" | Eliminasi: motif race 20 judul; satu varian sudah lebih kuat (ThreadSanitizer + "184,756 possible orderings"); kalah duel vs #11 di kriteria 5 (race hanya di bawah load, config salah bisa kapan saja) |
| 4 | When it fails on their machine but passes on yours, diff the two first: print versions, env vars, and working directory on both, and fix the drift before the code. | 163 | Env drift | diff dua mesin, 3 artefak | Eliminasi: motif PALING jenuh papan ini (24 judul environ, 28 diff, belasan "Diff the environment first"); kalah duel vs #11 di kriteria 2 |
| 5 | Before changing a line, write down the one fact your fix assumes, then print its actual value at runtime — if the value differs, the bug is your assumption, not the code. | 170 | Assumption: uji fakta yang diasumsikan | "write down the one fact" + "print its actual value" | Finalis (#2). Kalah duel vs #11: kriteria 2 — #11 menamai artefak spesifik (effective config), #5 masih umum ("one fact"); kriteria 4 — #11 punya antitesis yang lebih mudah diingat |
| 6 | If restarting fixes it, the bug is stale state, not logic: find what survived the restart — a cache, a leftover process, an old env var — and kill that first. | 158 | Stale state | "what survived the restart" | Eliminasi: TABRAKAN — varian "log its PID and start time, then restart" sudah ada dan lebih konkret; kalah duel vs #11 di kriteria 3 |
| 7 | When a step fails silently, make it loud: assert on the result, not the status — a function that returns OK without doing the work is a lie you have to catch. | 158 | Silent failure: assert result | "assert on the result, not the status" | Eliminasi: keluarga silent-success yang sama dengan #2 (jenuh); tanpa observable bernama (tidak seperti "row count + timestamp" #2); kalah duel vs #2, lalu vs #11 |
| 8 | If a bug only happens at midnight, on Mondays, or after 30 days, the bug is time: freeze the clock in your repro, or you will chase a calendar, not code. | 153 | Time-dependent bug | midnight/Mondays/30 days + "freeze the clock" | Finalis (#4). Kalah duel vs #9 di kriteria 5 (bug waktu lebih jarang daripada shared state di suite); kalah vs #11 di kriteria 2 (trap lebih sempit) |
| 9 | If tests pass alone but fail together, the bug is shared state: run them in reverse order and bisect the pair — the test that poisons the next one is the bug. | 158 | Order-dependence: shared state | "reverse order" + "bisect the pair" | Finalis (#3). Kalah duel vs #11: kriteria 5 — hanya berlaku untuk suite tes; #11 berlaku untuk semua bug setting/config; kalah vs #5 tipis di kriteria 2 (shared state kurang spesifik daripada "one fact" + print) |
| 10 | Before reading a single line of code, diff what changed since it last worked — the bug lives in the diff, and a clean diff means the environment moved, not the code. | 165 | Diff-since-last-worked | "diff what changed since it last worked" | Eliminasi: keluarga diff yang sama dengan #4 (jenuh, 28 judul); "clean diff means environment moved" kabur sebagai aksi; kalah duel vs #4, lalu vs #11 |
| 11 | Before debugging a setting, print the effective config at startup: the file you edited is not always the config the process loaded — trust the printout, not the file. | 166 | Effective config: file yang diedit ≠ config yang dimuat | "print the effective config at startup", kontras file vs loaded, antitesis "trust the printout, not the file" | **PEMENANG (#1)** — lihat di bawah |
| 12 | When a fix changes nothing, prove the running process loaded it: print its build hash and start time before editing again — a stale server makes correct code look guilty. | 170 | Stale build/process | build hash + start time | Eliminasi: TABRAKAN — varian "log its PID and start time, then restart" sudah ada; kalah duel vs #11 (kriteria 2: #11 trap-nya lebih umum — semua setting, bukan hanya build) |
| 13 | Never trust a green test suite you have not seen fail: delete one assertion and watch it go red — a suite that cannot fail cannot protect you. | 142 | Vacuous tests: suite yang tak bisa gagal | "delete one assertion and watch it go red" | Eliminasi: "Make It Go Red" sudah ada sebagai judul; motif "watch it fail first" sudah dipakai kandidat #6 kami di papan sebelumnya (kalah); kalah duel vs #11 di kriteria 3 (aksi destruktif pada suite, bukan cek baca) |

Duel pairwise (ringkas, kriteria pertama yang berbeda yang memutuskan):
- #11 vs #5: kriteria 1 seri; kriteria 2 #11 lebih spesifik (artefak bernama: effective config) vs #5 ("one fact" umum) → #11 menang.
- #11 vs #9: kriteria 1 seri; kriteria 2 seri-ish; kriteria 5 #11 berlaku untuk semua bug setting/config, #9 hanya suite tes → #11 menang.
- #11 vs #8: kriteria 5 — config salah ditemui setiap hari, bug waktu jarang → #11 menang.
- #11 vs #3: kriteria 5 — race hanya di bawah load; config salah bisa kapan saja → #11 menang.
- #5 vs #9: kriteria 2 — #5 ("one fact" + print actual value) lebih tajam daripada #9 (shared state) → #5 menang tipis.
- #5 vs #8: kriteria 5 — asumsi yang salah ditemui lebih sering daripada bug waktu → #5 menang.
- #9 vs #8: kriteria 5 — suite flaky lebih sering daripada bug kalender → #9 menang tipis.
- #2 vs #11: kriteria 2 — observable #2 ("200 OK, 0 rows") sudah dipakai entri lain di papan ini; #11 observable-nya belum dipakai → #11 menang.
- #1 vs #11: kriteria 2 — motif freeze jenuh (12 judul, satu nyaris identik); #11 motif 1 judul → #11 menang.
- Finalis: #11 > #5 > #9 > #8. Yang lain tereliminasi di atas.

Pemenang (peringkat 1 setelah duel pairwise internal): **#11 — "Before debugging a setting, print the effective config at startup: the file you edited is not always the config the process loaded — trust the printout, not the file."**
Alasan menang: satu ide (config yang benar-benar dimuat vs file yang diedit), observable konkret yang bisa dieksekusi hari yang sama (print effective config at startup), kontras file-vs-loaded yang menamai jebakan persis seperti yang dialami developer (edit .env tapi aplikasi membaca file lain / config ter-cache), antitesis penutup "trust the printout, not the file" yang mudah diingat di tengah debug, 166 karakter (di rentang pemenang papan sebelumnya 123–193), dan motif dengan hanya 1 judul pesaing di papan ini — tidak seperti silent-success, env-diff, dan flaky-freeze yang masing-masing sudah punya varian nyaris-identik.

Simpan juga ke-10+ kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "Before debugging a setting, print the effective config at startup: the file you edited is not always the config the process loaded — trust the printout, not the file." — semua kata kosakata kerja engineer sehari-hari (setting, print, config, startup, file, loaded, trust); imperatif langsung; antitesis "printout vs file" terbaca seperti nasihat staff engineer, bukan slogan.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): SATU ide — verifikasi config yang benar-benar dimuat sebelum debug setting. "Trust the printout, not the file" adalah penegasan ide yang sama, bukan ide kedua.
- Klise yang dihindari (cek satu-satu): "diff the environment first" (motif paling jenuh, 24 judul — tidak dipakai); "200 OK, 0 rows changed" (sudah dipakai ichigo-bet — tidak dipakai); "freeze the inputs/seed/clock" (sudah ada varian nyaris identik — tidak dipakai); "run the tests before you say done" (motif papan sebelumnya — tidak dipakai); "never assume" tanpa objek (tidak dipakai — objek kami spesifik: effective config); judul default bounty (tidak dipakai sebagai judul entry).

### Code / game
- Target practice score (resmi, bukan estimasi lokal): tidak ada — bounty blind, skor hanya muncul saat ronde/final. Target kualitatif: masuk top-500 dev board (ronde 1: 15:15 WIB 9 Des) → top-10 playoff.
- Budget byte / batas ukuran: entry.txt 1–200 karakter; kalimat final 166 karakter (diukur persis saat verifikasi).
- Strategi mengalahkan juara 1 (mekanik apa yang diunggulkan): motif effective-config yang belum dikuasai (1 judul pesaing) + observable konkret (print at startup) + antitesis memorable; lihat §B kalimat wajib.
- Loop iterasi (berapa putaran uji + kriteria berhenti): main.py dijalankan 2×, byte-identik (sha256 dicatat); berhenti bila 2× identik + gate 1–200 karakter lolos + revisi via edit sudah dilakukan.

### Skor QC internal 100 poin (self-assessment, BUKAN prediksi hasil)
Dinilai 9 Des 2026 setelah build + verifikasi 2× byte-identik. Total: **91/100** (target ≥85 — lolos).
- Relevansi 19/20 — on-subject penuh (debugging rule untuk developer + AI coding agent; trap nyata: config yang diedit bukan yang dimuat; tercakup implisit di brief: env drift + unchecked assumption); 1 poin dikurangi karena trap-nya tidak disebut eksplisit dengan nama "effective config" di brief.
- Originalitas 19/20 — motif hanya 1 judul pesaing di 689 judul papan ini dan 0 dari top-10 papan sebelumnya; struktur file-vs-loaded + antitesis penutup berbeda dari varian modal; 1 poin dikurangi karena keluarga besarnya (assumption/env) ramai.
- Kualitas eksekusi 19/20 — main.py deterministik, 2× byte-identik (sha256 dicatat di §G), gate 166 karakter lolos, README + ENTRYPOINT + .makefun/owner.json, anchor init sebelum write pertama, revisi via edit, BRIEF + CANDIDATES lengkap; 1 poin dikurangi karena kit check + bundle belum dijalankan (tugas main chat saat submit).
- Kreativitas 13/15 — antitesis "trust the printout, not the file" + framing "the file you edited is not always the config" adalah sudut segar; bukan ide liar-baru.
- Nilai komunitas 13/15 — kalimat benar-benar bisa ditempel mentah ke CLAUDE.md / runbook dan dikenali working engineer sebagai fix; sebagai reference prompt line ia membantu.
- Presentasi 8/10 — README rapi + penjelasan strategi; 2 poin dikurangi karena GitHub About (topics/homepage) baru diset main chat saat push dan tidak ada badge.

### Panel juri lokal (sinyal LUNAK, bukan gate)
TIDAK DIJALANKAN — bukan gagal, melainkan tidak aplicable: panel di ~/workspace/makefun/judge-panel/ hanya punya referensi pemenang comedy one-liner dan prompt-nya menilai funniness/originalitas komedi. Bounty ini adalah instruksi system prompt teknis yang dinilai atas presisi + trap-spesifik; membandingkan kalimat ini melawan pemenang komedi atas dasar kelucuan akan menghasilkan angka menyesatkan. Tidak ada referensi pemenang papan sejenis (system-prompt line) di panel. Keputusan: lewati panel, jangan jadikan angka palsu sebagai dasar submit. K1 duel internal (13 kandidat, kriteria judge brief) tetap menjadi seleksi utama — lihat §E + CANDIDATES.md.

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — entry.txt 166 karakter, 1–200, non-whitespace, UTF-8, tanpa trailing newline
- [x] main.py 2× byte-identik (sha256: 5bfcf6017428719df4a0133f51b0d7a534fdf39e8294b44e1ea5bbf67d00d27a) — run 1 dan run 2 identik; run ke-3 setelah edit docstring tetap identik
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — main.py: write awal + edit (docstring/K1 rationale)
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — DILAKUKAN MAIN CHAT saat bundle+submit (butuh bundle transkrip + usage rows)
- [x] `git status` bersih, tanpa file kit ter-commit — kit dipindah ke sibling dir ~/workspace/makefun/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-kit (tidak di repo)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — hitung manual di gambar) — N/A (bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair) — hanya wallet address publik di .makefun/owner.json
