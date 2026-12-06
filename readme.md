# sequential_sample — self-hosted

Category learning with the three features of a flag shown **one at a time** (PsychoJS,
static files, DataPipe → Google Drive). Built from `attention_cues`: screening, shape
checks, payment, bot checks and DataPipe saving work as they do there. The cue rings and
the fixed first-trial outcome were removed.

## Design

- Category structure in testing: type III over features A, B, C (`type3_AB`).
  A and B are each 75% predictive on their own, and C is 50%.
- Trial: an empty flag appears for 0.5 s (precue). Then each feature appears alone at its
  own place on the flag for 0.5 s (`time_dim`), with a gap of **T** s between features.
  F/K is accepted from the onset of the third feature for 3 s (`time_resp`), and a
  response ends the trial. Feedback (1.5 s) shows the three features together at their places with Correct!/Incorrect!. A response with RT ≤ 0.3 s
  adds a 2 s warning.
- **T** (between participants): 0 or 1 s, drawn at random, or set with `?delay=0|1`.
  Screening always uses T = 0.
- **Testing**: 2 blocks × 120 trials (15 epochs of the 8 stimuli). One block shows the
  features in the order a-b-c and the other in a-c-b. The order of the two blocks is random
  per participant, or set with `?first=abc|acb`.
- **Places**: the three places are the corners of a triangle. Which feature goes in which
  corner is random per block and fixed within it. Each block uses a new set of fractals.
- **Screening**: 3 blocks at T = 0, with sequential presentation and a random feature order per
  block. To pass a block, a participant needs 7 correct in a row within 130 trials (as in
  attention_cues).
- **Shape checks**: 4 in total (start and end of each testing block). Slide 5 says that 2 or
  more wrong means rejection.

### Data columns (per trial)

| column | meaning |
|---|---|
| `block_delay` | T of this block (s) |
| `seq_order` | order of the features shown: `abc` / `acb` in testing (lowercase); the random order in screening (uppercase, e.g. `CAB`) |
| `seq{1,2,3}_dim` | feature (A/B/C) shown 1st/2nd/3rd |
| `seq{k}_val`, `seq{k}_fractal` | its value (0/1) and fractal number |
| `seq{k}_onset` | planned onset (s, from the start of the stimulus routine) |
| `seq{k}_onset_drawn` | flip time when it appeared |
| `t_resp_on` | when the response window opens (= third onset) |
| `key_resp.rt` | RT from the onset of the third feature |
| `n_early_keys` | F/K presses before the response window (ignored) |
| `pos_A`, `pos_B`, `pos_C` | place of each feature (height units) |
| `ians`, `iresp`, `ifeed` | correct answer, response (0 = F, 1 = K, 1000 = none), feedback |

Per session (first row): `delay_test`, `delay_from_url`, `test_orders` (JSON),
`order_from_url`, `time_dim`, `time_resp`. Per block: `seq_slots`, `slot_pos`,
`block_delay`, `seq_order`, `pcorrect`, `incent`.

## Local check (nothing is sent anywhere)

Serve the folder (`python3 -m http.server 8000`) and open
`http://localhost:8000/index.html`. On localhost, PsychoJS downloads the CSV itself and
there is no redirect. The following check parameters only work on localhost:

- `?skipscreen=1`: start at the testing blocks
- `?ntest=10`: 10 trials per testing block
- `?nscreen=20`: at most 20 trials per screening block

They can be combined with `delay=` and `first=`, e.g.
`index.html?skipscreen=1&ntest=10&delay=1&first=acb`.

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
   - Without `delay`/`first`, both are random per participant.
   - For exact balance, run separate studies with `&delay=0` and `&delay=1`. Optionally also
     add `&first=abc` / `&first=acb`.
   - If you run several studies, exclude participants of the other studies on Prolific.
6. `index.html` loads the Prolific integrity script with the token copied from
   attention_cues. Replace it if Prolific gives a different token for this study.

## Files

- `main.js`: the experiment. `main-legacy-browsers.js` is the same file without the
  `import` lines. Regenerate it after editing `main.js` with
  `sed '11,17d' main.js > main-legacy-browsers.js` (check that the line numbers still
  match the `import … const { round } = util;` block).
- `images/make_instructions.py` makes `images/instruction/instruction.00{4,5,7,8}.jpeg`
  and copies slides 1, 2, 3, 6 and 9 from attention_cues. Its numbers (blocks, trials,
  duration, payment) must match `main.js`.
- Analysis scripts that read every `*.csv` must skip the `partial_*` files.
