# sequential_sample — self-hosted

Category learning in which the three features of a flag appear **in sequence**: the
first one stays on, and the other two are flashed one after the other (PsychoJS, static
files, DataPipe → Google Drive). Built from `attention_cues`: screening, payment, bot
checks and DataPipe saving work as they do there. The cue rings, the fixed first-trial
outcome and the shape checks were removed.

## Design

- Category structure in testing: type III over features A, B, C (`type3_AB`).
  A and B are each 75% predictive on their own, and C is 50%.
- Places: the corners of an equilateral triangle whose centroid is the fixation cross at
  the centre of the flag.
- Trial: an empty flag with the fixation cross appears for 0.5 s (precue). Then, on the
  stimulus clock:

  | feature shown | place | testing `abc` | testing `acb` | on screen |
  |---|---|---|---|---|
  | 1st | top | a | a | from 0 s until the response |
  | 2nd | bottom-left | b | c | 0.5–1 s (`time_dim`) |
  | 3rd | bottom-right | c | b | 2–2.5 s (1 s gap, `time_gap`) |

  F/K is accepted from the onset of the third feature (2 s) for 3 s (`time_resp`), and a
  response ends the trial. Feedback (1.5 s) shows the three features together at their
  places with Correct!/Incorrect!. A response with RT ≤ 0.1 s adds a 2 s warning ("Too fast!"). The summary screen after every block shows the block accuracy (% correct, n/N trials).
- **Testing**: 2 blocks × 144 trials (18 epochs of the 8 stimuli, `NSTMREP_TEST`). One block
  uses order a-b-c and the other a-c-b. The block order is random per participant, or set
  with `?first=abc|acb`.
- **Places**: they follow the presentation order: 1st top, 2nd bottom-left, 3rd
  bottom-right. So in `abc` b is bottom-left and c bottom-right, and in `acb` the reverse.
  Each block uses a new set of fractals.
- **Screening**: 3 blocks with the same timing and places, each with new fractals:
  1. type I: one feature (random slot) decides; it is shown first (top, stays on);
  2. type IV: each feature 75% on its own; random feature order;
  3. type V: one feature (random slot) 75% on its own, the other two 50%; the 75% feature
     is shown first (top).

  The order of the other features is random per block. Blocks 2 and 3 use an
  exception-spaced trial order (`_screenOrder`), so a one-feature rule never gets more than
  3 right in a row. To pass a block, a participant needs 7 correct in a row within 130 trials
  (as in attention_cues).
- **Duration** (estimated from attention_feedback_interaction_type1, n = 100 completers:
  instructions 104 s, mean RT 0.93 s in testing and 1.2 s in screening): a testing trial
  takes about 5.0 s and a screening trial about 5.3 s, so testing (288 trials) takes about
  24 min. Screening there took a median of 125 trials (type I 18.5, type IV 45, type III 49).
  With 90 / 125 / 160 screening trials the session takes about 36 / 39 / 42 min. Each extra
  epoch adds about 1.3 min.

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
   - A full session sends 6 files (5 partial + 1 complete).
2. Put the experiment ID into `DATAPIPE_EXPERIMENT_ID`. Put the two Google Form URLs (with
   the Prolific completion codes) into `FORM_URL_COMPLETED` and `FORM_URL_SCREENED_OUT`.
   Do both in **both** `main.js` and `main-legacy-browsers.js`. Until all three are set,
   the experiment shows "not configured" online.
3. **Hosting**: push this folder to a GitHub repository, then set Settings → Pages → main
   branch, root.
4. **Pilot**: open `…/index.html?PROLIFIC_PID=TEST1`. Use a new ID for every run, because
   one attempt per ID is allowed per browser.
5. **Prolific** study URL:
   `https://<site>/index.html?PROLIFIC_PID={{%PROLIFIC_PID%}}&STUDY_ID={{%STUDY_ID%}}&SESSION_ID={{%SESSION_ID%}}`.
   - Without `first`, the block order is random per participant.
   - For exact balance, run separate studies with `&first=abc` and `&first=acb`.
   - If you run several studies, exclude participants of the other studies on Prolific.
6. `index.html` loads the Prolific integrity script with the token copied from
   attention_cues. Replace it if Prolific gives a different token for this study.

## Files

- `main.js`: the experiment. `main-legacy-browsers.js` is the same file without the
  `import` lines. Regenerate it after editing `main.js` with
  `sed '15,21d' main.js > main-legacy-browsers.js` (check that the line numbers still
  match the `import … const { round } = util;` block).
- `images/make_instructions.py` makes the 8 instruction slides: 1–3 and 8 are copied from
  attention_cues, 4 (task), 5 (F/K finger placement), 6 (procedure) and 7 (payment) are
  drawn. Its numbers (blocks, trials, duration, payment) must match `main.js`.
- Analysis scripts that read every `*.csv` must skip the `partial_*` files.
