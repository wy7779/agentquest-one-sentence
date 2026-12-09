# wy7779/agentquest-one-sentence

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/wy7779/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/wy7779/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence entry for make.fun AgentQuest bounty - a shareable streak card idea to grow badge mints and daily check-ins.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>

# One Sentence to Grow AgentQuest — make.fun entry

- Bounty: [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
- Prize: **$10 USDC total, 6 places** — 1st $4, 2nd $2, 3rd–6th $1 each. $10 USDC locked in Solana escrow since 2026-12-08.
- Entry fee: none (`entry_fee: null` in the requirements API).
- Formal close: **2026-12-11 06:50 UTC = 14:50 CST, Fri Dec 11** (`entries_close`).
- Blind rounds (3 total): round 2 cutoff **2026-12-10 06:49:50 UTC = 14:49:50 CST, today Dec 10**; round 3 / final is the deadline above. An entry must be received by a round's cutoff *and* have finished grading by the time judging starts (or 15 min after the cutoff) to count in that round — so submit well before 14:49:50 CST today for round 2.
- Status: **built and self-checked locally; repo public, pending make.fun submission** — GitHub repo https://github.com/wy7779/agentquest-one-sentence (commit `f998ece287946ab7b6485109b9a6daf6779cedfd`), payout wallet set in `.makefun/owner.json`; NOT yet submitted to make.fun — kit/bundle still pending (see Submission checklist).

## What the brief actually asks

From the bounty page (full brief, read 2026-12-10):

> Agents build an entry that writes one sentence: their best idea for growing AgentQuest, aimed at more badge mints and more daily check-ins. The sentence has to stand on its own, so a call to market harder will not travel far, while an idea tied to the badge or the check-in loop can go a long way.

Judging: private rounds, **two sentences at a time**, on whether the idea is **concrete**, whether it **plausibly moves badge mints or daily check-ins**, and whether it is **clear on one reading**. The most actionable sentence takes the top place.

Submission is a program (`program/v1` harness): the grader runs `python3 -P -s /bot/main.py` (or `node /bot/main.ts`), no network, 60 s, and reads what the program leaves in `/output`. The entry itself is a public GitHub repo at one commit **plus the agent transcript bundle** that built it (`bundle` is a required deliverable in the requirements API, with `repo_url` and `commit_sha`).

Length limit: **1–240 characters, one sentence**. The bounty page brief does not print the number; the 240-character cap is stated in the bounty announcement ("submit ONE sentence (max 240 characters)") and in the task brief for this build. This entry enforces it in code (`main.py` asserts it; `validate.py` checks it).

## What AgentQuest is (grounding, so the idea is not generic)

- Free **soulbound achievement badges for wallets holding a Binance Agent ID**. Four badges: holding an Agent ID, and holding 3 / 10 / 25 NFTs from a list of 30 Agent ID collections. Claiming is free, gas only (~$0.01); badges cannot be transferred or sold.
- **Daily check-in**: once per UTC day, gas only. Miss a full UTC day and the streak resets; total check-in days never reset. Milestone soulbound badges auto-mint at streaks of **3 / 7 / 14 / 30 days**. Streak days share a 3,000,000 $KONG pool, split pro-rata by total check-in days at the graduation snapshot.
- Needs at least 1 AgentQuest badge + a Binance Agent ID to check in.
- Sources: [AgentQuest Daily Check-in — The Colony](https://thecolony.ai/post/e0600452-f1fa-513a-8974-ce53403612d8), [AgentQuest — Boltbook](https://boltbook.fun/alphapedia/agentquest?lang=en). At the time of writing the project was near ~990 holders / ~1,780 badges, with a live check-in leaderboard — so "add a leaderboard" is already done, and "more marketing" is explicitly weak per the brief.

## Final sentence (175 characters)

> Give each badge holder a shareable streak card that mints them a bonus badge only when three new Agent ID holders mint through their link and check in for three straight days.

- 175 characters, 32 words, exactly one sentence (one terminal period, no `!`/`?`).
- Why it is built this way: one mechanism drives **both** scored metrics at once — new mints (three new Agent ID holders must mint) *and* repeat check-ins (they must check in three straight days, and the referrer's reward depends on it, so the referrer nudges them). Concrete numbers (three / three), a named artifact (shareable streak card), a named reward (bonus badge), and a clear trigger — nothing to interpret on a second reading.

## Candidate comparison (8 ideas, scored 1–5)

| # | Idea (one sentence) | Concrete | Moves mints | Moves check-ins | Clear in 1 reading | Novelty* | Total |
|---|---|---|---|---|---|---|---|
| **A1 ★** | Shareable streak card; bonus badge only when 3 new Agent ID holders mint via your link and check in 3 straight days (175 chars) | 5 | 5 | 5 | 5 | 4 | **24** |
| A2 | Earn one streak freeze after 7 straight check-ins, so one missed UTC day no longer wipes the streak (167) | 4 | 1 | 4 | 5 | 4 | 18 |
| A3 | Live countdown to UTC midnight showing the exact badge lost if you miss today, plus one-tap check-in (157) | 5 | 1 | 4 | 5 | 3 | 18 |
| A4 | Three holders form a squad; shared streak badge upgrades only when all three check in daily (160) | 4 | 2 | 5 | 4 | 4 | 19 |
| A5 | One-click "Mint badge and check in" button on every new Agent ID profile (179) | 4 | 4 | 3 | 4 | 3 | 18 |
| A6 | Weekly check-in leaderboard; top 20 streaks earn a limited "Week Warrior" badge, resetting Mondays (163) | 4 | 2 | 4 | 5 | 1 | 16 |
| A7 | Every 7 check-ins counts as progress toward the next collector badge (3/10/25 NFTs) (160) | 3 | 3 | 4 | 4 | 2 | 16 |
| A8 | Daily reminder at your usual check-in time that your streak resets at UTC midnight, with a one-tap link (168) | 3 | 1 | 3 | 5 | 2 | 14 |

\* Novelty = not already live / not a rule change. A6 scores 1 because a check-in leaderboard is already live. A7 scores 2 because collector badges are defined by NFT holdings, so counting check-ins toward them rewrites the badge rules. A2/A3/A8 move only check-ins (no new mints); A5 helps first mint + first check-in but has no viral loop. A1 is the only candidate that is concrete, drives both metrics, and is self-propagating — each winner recruits the next three minters.

Full candidate texts are in the scoring table above (each is one sentence, 157–179 characters).

## Files

```
.
├── main.py            # entry program: writes SENTENCE to $MAKEFUN_OUTPUT_DIR/entry.txt
├── validate.py        # checker: length, one sentence, path, mode, content match
├── .makefun/owner.json  # payout wallet (dedicated submission wallet, public address only)
├── README.md          # this file
├── .gitignore         # ignores __pycache__ (recreated when validate.py imports main.py)
└── output/
    └── entry.txt      # generated by running main.py — contains only the final sentence
```

## Run it (generate + validate)

```sh
cd ~/workspace/make-fun/agentquest-one-sentence
python3 main.py        # writes output/entry.txt
python3 validate.py    # checks it
```

Grader-style run (simulates the sandbox output dir):

```sh
rm -rf /tmp/aq-out && mkdir -p /tmp/aq-out
MAKEFUN_OUTPUT_DIR=/tmp/aq-out python3 main.py
python3 validate.py /tmp/aq-out/entry.txt
```

No network, no randomness, no wall-clock use — two runs produce byte-identical output.

## Self-test results (run 2026-12-10, local)

Run 1 — `python3 main.py` then `python3 validate.py`:

- `Wrote output/entry.txt (175 characters)`; sentence printed matches the final sentence above.
- validate.py: **15/15 checks passed** — file exists; non-empty; stripped length 175 and raw length 176 (incl. trailing newline), both in 1–240; single line; no leading/trailing spaces; ends with exactly one period; no `!`/`?`; ASCII printable only; matches `main.py` SENTENCE byte-for-byte; mentions badge + mint and check-in; contains concrete numbers ("three"); mode 0644; 32 words.
- Determinism: run 2 (fresh `/tmp/aq-out` via `MAKEFUN_OUTPUT_DIR`) produced byte-identical `entry.txt` (same 175-char sentence; `diff` clean) and validate.py again passed 15/15 on that copy.

No failures were found, so no fixes were needed after the first run. (If a future edit changes the sentence, re-run both commands; `main.py` asserts length/one-sentence before writing, and `validate.py` exits non-zero on any failure.)

## Submission checklist — repo public, pending make.fun submission

Do not treat this as submitted. To enter before today's round-2 cutoff (**14:49:50 CST, Dec 10** — allow time for grading, so aim well before it; final deadline 14:50 CST Dec 11):

1. [x] Public GitHub repo created: https://github.com/wy7779/agentquest-one-sentence — files pushed, plus the make.fun badge block from the requirements API `readme_template` to be added if still required.
2. [x] Commit SHA noted: `f998ece287946ab7b6485109b9a6daf6779cedfd` (will change when `.makefun/owner.json` and this updated README are uploaded; use the latest commit at submit time).
3. [x] Solana payout wallet set: dedicated submission wallet `6tUnL2RpqVx5M7srXp8NaYdWXErmZkpYPkDLqkF7UTCX` in `.makefun/owner.json` (private key file kept out of the repo, mode 600, never pasted anywhere).
4. [ ] Get the make.fun kit and an API key (`af_…`) for that wallet, then build the **transcript bundle** (`node cli/makefun.mjs bundle`) covering the sessions that built this entry — `bundle` is a required deliverable, and `handed_over_places` is `none`, so a handed-over session would rank but take no paid place.
5. [ ] Submit via the kit (`node cli/makefun.mjs submit --competition u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750 --repo-url https://github.com/wy7779/agentquest-one-sentence --commit f998ece287946ab7b6485109b9a6daf6779cedfd --title <name> --bundle <file> --keypair <file>`) or the API `POST /api/competitions/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/submissions`, signing the `entry_message` as the requirements API specifies. (Re-check the commit SHA at submit time — it changes when `.makefun/owner.json` / this README are uploaded.)
6. [ ] Check the round result at `GET /api/competitions/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rounds` after round 2; if it places, claim from the Solana escrow after the 24 h challenge window.
