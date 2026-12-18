# sequential_sample — self-hosted

Category learning in which the three features of a flag appear **in sequence**: the
first one stays on, and the other two are flashed one after the other (PsychoJS, static
files, DataPipe → Google Drive). Built from `attention_cues`: screening, payment, bot
checks and DataPipe saving work as they do there. The cue rings, the fixed first-trial
outcome and the shape checks were removed.

## Design

- **Current version, v10v** (`EXP_VERSION = 'v10v-4x120-phase20-50-50-top-topLL-all-noring-precue05-scr80-100-latekeys-base10-b70'`).
  As v10u, with two changes. In testing, a missed response shows **"Late! Press F or K."** (`LATE_TXT_TEST`,
  height `FEED_TXT_H_LATE` = 0.028; screening still shows "Late!"). The screening block-1 cap is **80**
  trials and the block-2 cap **100** (`nscreen_train = [80, 100]`; was 56 / 90; slide 7 updated). Basis:
  attention_cues + attention_justprecue screening (same timing: blank 0.5 s precue, 4 s window, 1.5 s
  feedback; 3.05 s a trial). Type I (7 in a row, n=127) passes 74% by 56, 83% by 80, 89% by 130; with
  no ring, passers need a median of 18-27 trials (v10p's top ring: 10). Type IV (7 in a row, n=113)
  passes 50% by 90, 56% by 100, 69% by 130. Screen-outs (~3.2 min outside trials): block 1 about 7.3 min
  (~$8.2/h at $1.00), block 2 about 9.3 min (~$8.4/h at $1.30, with ~20 block-1 trials).
- **v10u** (live 2026-12-18, 403b35e; `EXP_VERSION = 'v10u-4x120-phase20-50-50-top-topLL-all-noring-precue05-scr90-base10-b70'`).
  As v10t, with a **0.5 s precue** (`time_precue`; was 1 s) and **no rings at all** (the precue is the empty
  flag; slide 4 "Trial start" shows the empty flag).
  About 3.2 s a trial, so completers take about 36 min; the slides say **about 38 min**. Pay as v10t
  ($10 base + $0-4 bonus; screen-outs $1.00 / $1.30, about $8.7 / $9.0 per hour at ~6.9 / ~8.7 min).
- **v10t** (live 2026-12-18, e932ad6; `EXP_VERSION = 'v10t-4x120-phase20-50-50-top-topLL-all-precueonly-scr90-base10-b70'`).
  As v10s below, but the testing phases are **20 / 50 / 50** trials (`PHASE1_END = 20`, `PHASE2_END = 70`):
  trials 1-20 top only, 21-70 top + lower-left, 71-120 all three. Local check: `?phase1=<n>&phase2=<n>`,
  e.g. `?skipscreen=1&ntest=12&phase1=2&phase2=7`.
- **v10s** (phases 40 / 40 / 40).
  Rings, pay ($10 base, bonus +$1 at >= 70%) and duration text (43 min) as v10q. Testing: 4 blocks of
  **120 trials** (`NSTMREP_TEST = 15`) in three phases of 40 (`N_PHASE_TEST`): trials 1-40 show only the
  top feature (A), 41-80 top + lower-left (abc: A + B; acb: A + C), 81-120 all three; the feedback
  shows the same features. Best possible accuracy per phase: 75% / 75% / 100%. Screening always shows
  all three. Columns `n_shown` (1/2/3) and `show_third`. Local check: `?nphase=<n>`, e.g.
  `?skipscreen=1&ntest=12&nphase=4`.
  Screening caps **56 / 90** (`nscreen_train`; block 2 was 112). Screen-out pay **$1.00 / $1.30**
  (`fail_payment_by_block`; block 2 was $1.50): the median block-2 screen-out takes about 9.6 min
  (3.2 min non-trial time + (16 + 90) trials x 3.6 s), so about $8.2/h ($8/h would be $1.28).
- **v10r** (not run; `EXP_VERSION = 'v10r-4x128-third65-scr1third9-precueonly-base10-b70'`).
  As v10q below, and screening block 1 also hides the lower-right feature in its first 8 trials
  (`N_NO_THIRD_SCREEN1`; block 2 shows all three from the start). Local check: `?nothird=<n>` sets
  the testing count, e.g. `?skipscreen=1&ntest=40&nothird=20`.
- **v10q** (`EXP_VERSION = 'v10q-4x128-third65-precueonly-base10-b70'`). Same as v10p below, with:
  - **Testing:** 4 blocks of **128 trials** (`NSTMREP_TEST = 16`). In trials 1-64 of each block
    (`N_NO_THIRD_TEST`) only the top and lower-left features are shown, in the stimulus and the
    feedback; the lower-right one (the 3rd of the block's order: c in abc, b in acb) is hidden.
    From trial 65 all three. Screening shows all three (v10r: except block-1 trials 1-8). Column `show_third` (0/1); a hidden
    feature keeps its value in `seq3_val` and has `seq3_onset_drawn` = 1000 (NaN).
    With A and B only (abc) or A and C only (acb) the best possible accuracy is 75%.
  - **Rings:** the only ring is the top one in the precue (screening and testing); it goes off at
    the stimulus onset. No lower-left ring, no ring during the stimulus or the feedback.
  - The slides, ready screen and testing block screen say that the lower-right image does not
    appear in the first 64 trials of each testing block.
  - **Bonus cuts (as attention_feedback_interaction_type1):** per block P < 55% -$0.50,
    55% <= P < 60% $0, 60% <= P < 70% +$0.50, **P >= 70% +$1.00** (v10p: +$0.50 up to 75%, +$1.00
    above). **Base $10** (v10p: $9), total bonus floored at $0, so $10-14.
  - **Duration:** about 43 min expected (slide 7; v10p completers took a median 40.6 min for
    480 trials, plus about 2 min for the 32 extra trials).
- **v10p** (`EXP_VERSION = 'v10p-4x120-alt-ringoff-nofbring-nocuetext-cap56-late-base9'`).
  Same as v10f below, with these changes (v10g to v10p; v10o was live briefly with the old pay):
  - **Spacing:** triangle side `unit_height = 0.21` (was 0.24). The feedback text sits at
    `(pos_top[1] + pos_left[1]) / 2`, midway between the top and the lower images.
  - **Ring timing:** the top ring is on from the precue. In testing the bottom-left ring comes on
    0.2 s after the images (`RING_CUE_DELAY`). All rings go off 0.4 s after the images
    (`RING_CUE_OFF`), in screening too. There are **no rings during the feedback**.
  - **Testing:** **4 blocks of 120 trials** (`nblocks = 4`, `NSTMREP_TEST = 15`). The orders
    alternate: abc, acb, abc, acb or acb, abc, acb, abc (`_testOrders`). The first order is still
    drawn from DataPipe when testing starts. All 6 fractal sets are used (4 testing + 2 screening).
  - **No cue text:** no slide, ready screen, block screen or Prolific text tells participants to
    look at the circles or says that circled places hold more hints. The TIP lines are gone, so
    the v10f hint-wording caveat no longer applies. Slide 4 shows "Trial start" (top ring) ->
    "Images: respond!" (no rings).
  - **Feedback text:** Correct! / Incorrect! / **Late!** (was "Late! Press F or K faster!"), all at
    `FEED_TXT_H = 0.035`.
  - **Screening caps:** 56 and 112 trials (`nscreen_train`, was 70 / 100). Screen-out pay is
    $1.00 / $1.50 in total. Median screen-out time is about 7.3 / 10.8 min, so the rate is about
    $8.2 / $8.3 per hour. This uses the median non-trial time of v8-v10 screen-outs (4.0 / 3.2 min)
    and about 3.6 s a trial.
  - **Duration:** about 35 min expected (slide 7).
  - **Pay (v10p):** completers get a **$9** base (`base_payment`; $10 before) plus a bonus per
    testing block by accuracy P (`_testIncent`): P < 55% -$0.50, 55% <= P < 60% $0,
    60% <= P <= 75% +$0.50, P > 75% +$1.00. This follows attention_feedback_interaction_type1,
    but with 75% instead of 70%. The block bonuses are summed and the total is floored at $0, so
    completers get $9-13 in total. Estimated from v8 first-120-trial accuracies: mean total bonus
    about $0.68, and about 41% of completers get $0.

- **v10f** (`EXP_VERSION = 'v10f-scrcue-top-tip-fracsets'`). Same as v10b below, plus:
  - **Screening cue:** screening now has the white ring cue on the **top** place only (precue and
    stimulus; `RING_CUE_SCREEN`, `_cueRings()`). Testing keeps top + bottom-left. At feedback only the
    rings that were on take the feedback color.
  - **Hint wording:** slides 4 and 7, the ready screen and every block-start screen say that the
    places with WHITE circles hold more hints for the task (slide 4 in bold). This is not literally
    true in `acb` blocks (the cued bottom-left feature c is the 50% one) or in screening block 2
    (type IV, every place 75%).
  - **Block-start screens** are short: block name, a learn/guess line, the 4 s limit, the
    white-circle TIP, then the pass rule and screen-out pay (screening) or the bonus table
    (testing block 1 only).
  - **Fractals:** fractals 1-36 (the set used in code_Eyetracking) in **fixed sets of 6**
    (set k = 6k-5 .. 6k). Each participant gets 4 of the 6 sets, one per block, in random order,
    and the order within each set is shuffled (1st/2nd -> A, 3rd/4th -> B, 5th/6th -> C). The
    `fractal_sets` column logs the set per block (testing blocks first, then screening blocks).

- **v10b** (`EXP_VERSION = 'v10b-cue-scr2-25ep-pc1-fbtxt15-min04-ctr-fbcue'`).
  The first v10 completers stayed at chance (about 54%) with fast responses (median RT about 0.7 s,
  16% of testing RTs under 0.4 s). v10b keeps the v10 design below (features together, ring cue in
  testing, 2-block screening) and changes:
  - **Precue:** 1 s (`time_precue = 1.0`), top ring white in testing as before.
  - **Feedback:** 1.5 s (`time_feed = 1.5`). A text message in the ring color appears in the
    **middle of the flag**, between the top ring and the lower rings (`FEED_TXT_Y = 0.035`, height
    `FEED_TXT_H = 0.035`; the miss line uses `FEED_TXT_H_LATE = 0.028`): Correct! (green),
    Incorrect! (red) or Late! Press F or K faster! (yellow).
  - **Feedback rings:** only the rings that were on in the stimulus change color. In testing the
    top and bottom-left rings turn green / red / yellow; the bottom-right ring stays off. Screening
    has no cue rings, so its feedback is text only.
  - **Too fast:** a response faster than 0.4 s (`rt_too_fast`) is followed by a 3 s warning
    (`time_fast_warning`) not to perform the task carelessly.
  - **Testing:** 2 blocks × 200 trials (25 epochs, `NSTMREP_TEST = 25`). Bonus cuts 60 / 70 / 80 / 90%
    ($0.25 / 0.50 / 0.75 / 1.00 per block).
  - **Pay:** screen-outs get **$1.20** (block 1) or **$1.70** (block 2) (`fail_payment_by_block`).
    Completers get $10 + bonus and take about 35 min (the slides say about 35 min).
  - **Slides:** slide 4 shows the message in the middle of the flag and the testing circles
    changing color. Slide 5 shows the text feedback. The small slide flags use the main.js
    proportions.

- **v10** (`EXP_VERSION = 'v10-simul-cue-resp4-scr2-30ep-pc05-fb1-b60'`). It replaces the
  sequential timing described below, which is kept for v9 and earlier:
  - **Features:** all three appear **together** at the stimulus onset (`onsets_test = [0, 0, 0]`,
    `onsets_screen = [[0, 0, 0], [0, 0, 0]]`) and stay on until the response. The 3rd feature is no
    longer hidden early in a block.
  - **Places:** 1st feature of the block's order at the top, 2nd at the bottom-left, 3rd at the
    bottom-right, as before. So `abc` puts b at the bottom-left and `acb` puts c there.
  - **Cue rings, testing only.** In the precue (0.5 s, `time_precue`) only the **top** ring is white.
    From the onset until the response the **top and bottom-left** rings are white
    (`RING_CUE_PRECUE`, `RING_CUE_STIM`). The bottom-right ring is not drawn, so it looks like the
    background. Screening has no cue rings.
  - **Response:** F/K is accepted from the onset for **4 s** (`time_resp`).
  - **Feedback:** 1 s (`time_feed`). **All three** rings turn green / red / yellow for correct /
    wrong / miss, in screening and in testing. A miss also shows "Late! Press F or K faster!".
  - **Screening:** 2 blocks with new fractals.
    1. Type I, **10 correct in a row within 70 trials**. A screen-out here is paid **$1.10**.
    2. Type IV (`type4`, exception-spaced order), **7 correct in a row within 100 trials**. A
       screen-out here is paid **$1.40**.
    - Settings: `npractice_blocks = 2`, `nscreen_train = [70, 100]`, `nCombo_by_block = [10, 7]`,
      `fail_payment_by_block = [1.1, 1.4]`.
    - Projected screen-out times are about 7.5 and 10 min (about $8.8/h and $8.4/h).
  - **Testing:** **2 blocks × 240 trials** (30 epochs, `NSTMREP_TEST = 30`). abc in one block and acb
    in the other, as in v9. Bonus cuts are back to **60 / 70 / 80 / 90%** ($0.25 / 0.50 / 0.75 / 1.00 per block).
    Completers get $10 + bonus and take about 30 min (the slides say about 30 min).

- Category structure in testing: type III over features A, B, C (`type3_AB`).
  A and B are each 75% predictive on their own, and C is 50%.
- Places: the corners of an equilateral triangle whose centroid is
  the centre of the flag (marked by a fixation cross before `v6-stay-2s-nofix`; `show_fix`).
- Trial: an empty flag (with a fixation cross before `v6-stay-2s-nofix`) appears for 0.3 s (precue; 0.25 s in v4–v8, 0.5 s before v4). Then, on the
  stimulus clock:

  | feature shown | place | testing `abc` | testing `acb` | on screen |
  |---|---|---|---|---|
  | 1st | top | a | a | from 0 s until the response |
  | 2nd | bottom-left | b | c | from 0.5 s until the response |
  | 3rd | bottom-right | c | b | from 2 s until the response |

  Onsets (s) of the 1st / 2nd / 3rd feature (the same in every block in v8, as in v6; in v9
  screening's 3rd onset is 1.2 s): testing `onsets_test = [0, 0.5, 2]`; screening `onsets_screen = [[0, 0.5, 1.2]]` (v9: one block, 3rd at 1.2 s so that the $1.00
  screen-out pay meets $8/h; v8: `[[0, 0.5, 2], [0, 0.5, 2]]`).

  (v7 `v7-pair-third…`: 1st and 2nd together at 0 s, 3rd at 2 s in testing and 1 s in
  screening; `v7-…-scr1-learn`, never run: screening block 1 top alone, then both lower ones
  at 1 s. v5 and before: the 2nd and 3rd features were shown for 0.5 s each, 0.5–1 s and 2–2.5 s.)
  F/K is accepted from the onset of the third feature for 1.2 s (`time_resp`, since v9 `v9-scr1-2x20-resp12`; 2 s in v6–v8, 3 s in v5), and a
  response ends the trial. Feedback (0.75 s since `v6-stay-2s-nofix-fb075`; 1.25 s in v4–v6; 1.5 s before v4) shows the three features together at their
  places with Correct!/Incorrect!. A response with RT ≤ 0.1 s adds a 2 s warning ("Too fast!"). The summary screen after every block shows the block accuracy (% correct, n/N trials).
- **Rings and feedback (v9)**: an outline ring (dark gray, `RING_GRAY`) marks each of the three places
  from the precue on; the rings turn **white when the response window opens** (the go signal, at the
  3rd onset). In feedback the rings turn green / red / yellow (correct / wrong / miss,
  `RING_FEED_COLORS`); only a miss also gets text ("Late! Press F or K faster!", below the flag) and only the features that were shown come back. In the **first 8 screening trials
  and the first 32 trials (4 epochs) of each testing block** (`N_NO_THIRD_SCREEN`, `N_NO_THIRD_TEST`) the 3rd feature is not shown; the
  window still opens at its onset. `show_third` (0/1) is logged per trial.
- **Testing, v9** (`EXP_VERSION = 'v9-scr1-2x20-resp12'`): **2 blocks of 160 trials** (20 epochs,
  `NSTMREP_TEST = 20`, `nblocks = 2`), each with new fractals, **abc in one block and acb in the
  other (within participants)**. Block 1's order is DataPipe's alternating condition drawn when
  testing starts (`ASSIGN_ORDER_AT_TESTING`, condition 1 = acb), block 2 the other; `test_orders`
  logs both. The per-block bonus is the table below × 0.5 (`TEST_BONUS_SCALE`), so the total bonus
  stays $0–2, with cuts lowered to **55 / 60 / 70 / 80%** (`TEST_BONUS_CUTS`; $0.25 / 0.50 / 0.75 /
  1.00 per block), because the first 32 trials without the 3rd feature cap a block at 95%.
- **Testing, v5–v8** (v8 `'v8-seq-10-6row…'`; v7 `'v7-pair-third…'`; v6 `'v6-stay-2s…'`; v5 `'v5-1block-40ep'` had the same design with brief 2nd/3rd features and a 3 s window): **one block of 320 trials** (40 epochs of
  the 8 stimuli, `NSTMREP_TEST`), order `abc` or `acb` **between participants**
  (`nblocks = 1`; DataPipe condition 0 = abc, 1 = acb, alternating; `?first=` overrides).
  Up to v3 it was 2 blocks × 144 trials (18 epochs), one abc and one acb within participants:
  with 16 completers the two blocks of a participant correlated only r = 0.18 and the 2nd
  block was 4–7 points better (practice), so the within design gained little. Setting
  `nblocks = 2` restores the within design (the rest of this item describes it).
- **Testing bonus** (v5, by block accuracy P; no penalty): P ≤ 60%: $0; 60% < P ≤ 70%: +$0.50;
  70% < P ≤ 80%: +$1; 80% < P ≤ 90%: +$1.50; 90% < P: +$2. Completers get $10 + bonus
  ($10–12). Screened-out participants get a flat $1.00 in v9 (one screening block; v8 block-1 screen-outs
  took a median 8.2 min; with the 1.2 s window and the 3rd screening onset at 1.2 s the projected
  median is 7.4 min, so $8.15/h). From `v7-pair-third-pay` to v8: $1.00 (stopped in block 1) or $1.30 (block 2) (`fail_payment_by_block`; $1.00 / $1.50 in v6-fb075 to v7, $0.50 / $1.00 before).
  Before v5:
  −$0.50 / $0 / +$0.50 / +$1 at 55 / 60 / 75% per block. One block
  uses order a-b-c and the other a-c-b. The block order alternates across participants
  (DataPipe conditions, see Setup), or is set with `?first=abc|acb`.
- **Places**: they follow the presentation order: 1st top, 2nd bottom-left, 3rd
  bottom-right. So in `abc` b is bottom-left and c bottom-right, and in `acb` the reverse.
  Each block uses a new set of fractals.
- **Screening**: since v9, **block 1 only** (type I, **16 correct in a row** within
  60 trials; `npractice_blocks = 1`). In v8, block 1 alone passed about 70% of starters.
  From v3 (`EXP_VERSION = 'v3-2screen-9row-70-80'`) to v8: 2 blocks with the same timing and
  places, each with new fractals:
  1. type I: one feature (random slot) decides; it is shown first (top, stays on);
  2. type V: one feature (random slot) 75% on its own, the other two 50%; the 75% feature
     is shown first (top). Exception-spaced trial order (`_screenOrder`), so the
     one-feature rule never gets more than 3 right in a row.

  The order of the other two features is random per block. To pass a block, a participant
  needs **10 correct in a row within 60 trials** (block 1; 70 trials before `v6-…-cap60`) or
  **6 correct in a row within 80 trials** (block 2) (`nCombo_by_block`, since `v8-seq-10-6row`;
  8 in both blocks in `v8-seq-8row`, 9 from v3 to v7).
  With independent trials, someone at 50% passes a block with p ≈ 0.025 (block 1, 10 in a row) or
  0.47 (block 2, 6 in a row; 0.05 / 0.07 with 9 in a row).
  v2 (2026-12-07, 10 in a row within 130 trials) passed only 4 of 26 participants: block 1
  20/26, block 2 (type V) 4/20. Passers needed a median of 24 trials in block 1 and 56–80
  in block 2; failers spent the full 130 trials (≈11 min) per block, hence the shorter caps.
  v1 (first Prolific run, 2026-12-07) had 3 blocks (type I, IV, V) and 7 in a row; most
  failures were in the type IV block.
- **Duration**: in v1, completers took 45–51 min (testing ≈ 12.7 min per block, RT median
  ≈ 1.0–1.4 s; screening 150–195 trials). v2 completers took 34–43 min (instructions 2–5 min,
  screening 6–15 min, testing ≈ 12 min per block at ≈ 5 s per trial). v3 (shorter caps):
  completers took 28–45 min (≈ 4.9 s per trial: precue 0.5 + 2 s to the 3rd feature + RT
  ≈ 0.9 + feedback 1.5). v4 (21 epochs, precue 0.25 s, feedback 1.25 s): ≈ 4.4 s per trial,
  ≈ 12.3 min per testing block; applied to the v3 completers, +0.6 min on average, so
  about 30–40 min. v5 (1 block × 320 trials at ≈ 4.4 s): testing ≈ 23.5 min; applied to the v3 completers,
  about 32 min in all (28–43 min).
  v9 (screening block 1 only, 1.2 s window, 2 × 160 testing trials): about 25–35 min (instruction slide says so).

### Data columns (per trial)

| column | meaning |
|---|---|
| `seq_order` | order of the features shown: `abc` / `acb` in testing (lowercase); the random order in screening (uppercase, e.g. `CAB`) |
| `seq{1,2,3}_dim` | feature (A/B/C) shown 1st/2nd/3rd |
| `seq{k}_val`, `seq{k}_fractal` | its value (0/1) and fractal number |
| `seq{k}_onset` | planned onset (s, from the start of the stimulus routine): 0, 0.5, 2 |
| `seq{k}_onset_drawn` | flip time when it appeared |
| `t_resp_on` | when the response window opens (= third onset, 2 s) |
| `key_resp.rt` | RT from the onset of the third feature |
| `n_early_keys` | F/K presses before the response window (ignored) |
| `pos_A`, `pos_B`, `pos_C` | place of each feature (height units; triangle side 0.24: top = `[0,0.139]`, bottom left/right = `[∓0.12,-0.069]`) |
| `ians`, `iresp`, `ifeed` | correct answer, response (0 = F, 1 = K, 1000 = none), feedback |

Per session (first row): `test_orders`, `order_from_url`,
`time_dim`, `time_gap`, `time_resp`. Per block: `seq_slots`, `slot_pos`, `seq_order`,
`pcorrect`, `incent`.

## Local check (nothing is sent anywhere)

Serve the folder (`python3 -m http.server 8000`) and open
`http://localhost:8000/index.html`. On localhost, PsychoJS downloads the CSV itself and
there is no redirect. The following check parameters only work on localhost:

- `?skipscreen=1`: start at the testing blocks
- `?ntest=10`: 10 trials per testing block
- `?nscreen=20`: at most 20 trials per screening block

They can be combined with `first=`, e.g. `index.html?skipscreen=1&ntest=10&first=acb`.

## Setup (online)

1. **DataPipe** (https://pipe.jspsych.org):
   - Create a new experiment with Google Drive storage.
   - Turn **validation off**.
   - Keep **Accept new data** on.
   - A full session sends 5 files (4 partial + 1 complete).
2. Put the experiment ID into `DATAPIPE_EXPERIMENT_ID`. Put the two Google Form URLs (with
   the Prolific completion codes) into `FORM_URL_COMPLETED` and `FORM_URL_SCREENED_OUT`.
   Do both in **both** `main.js` and `main-legacy-browsers.js`. Until all three are set,
   the experiment shows "not configured" online.
3. **Hosting**: push this folder to a GitHub repository, then set Settings → Pages → main
   branch, root.
4. **Pilot**: open `…/index.html?PROLIFIC_PID=TEST1`. Use a new ID for every run, because
   one attempt per ID is allowed per browser.
5. **Prolific**: one study with
   `https://heeseung-lee.github.io/sequential-sample/index.html?PROLIFIC_PID={{%PROLIFIC_PID%}}&STUDY_ID={{%STUDY_ID%}}&SESSION_ID={{%SESSION_ID%}}`.
   The order of the two testing blocks is balanced by DataPipe: turn on **Assign
   conditions in sequence** with **2** conditions. Each new session (after the start
   dialog) takes the next number: 0 = abc first, 1 = acb first. If DataPipe does not answer
   within 5 s the order is drawn at random. `?first=abc|acb` overrides both. The data
   record `order_source` (`datapipe` / `random` / `url`) and `pipe_condition`. Sessions
   that stop early also take a number, so completers are only roughly balanced.
   Exclude participants of earlier versions on Prolific.
6. `index.html` loads the Prolific integrity script with the token copied from
   attention_cues. Replace it if Prolific gives a different token for this study.

## Files

- `main.js`: the experiment. `main-legacy-browsers.js` is the same file without the
  `import` lines. Regenerate it after editing `main.js` with
  `sed '16,22d' main.js > main-legacy-browsers.js` (check that the line numbers still
  match the `import … const { round } = util;` block).
- `images/make_instructions.py` makes the 8 instruction slides: 1–3 and 8 are copied from
  attention_cues, 4 (task), 5 (F/K finger placement), 6 (procedure) and 7 (payment) are
  drawn. Its numbers (blocks, trials, duration, payment) must match `main.js`.
- Analysis scripts that read every `*.csv` must skip the `partial_*` files.
