---
name: workout-memory
description: Track gym workouts and conservative progression.
---

# Workout Memory

## Purpose

Track the user's gym exercises, machine/cardio/bodyweight settings, sets, reps, body parts, aliases, and conservative progression.

This skill is for practical gym workout memory: machines, cardio, Power Plate/vibration work, and bodyweight variations. It is not medical advice and not aggressive personal training.

## Source of Truth

Use these files:

- ~/Health/Workout/workout_log.jsonl
- ~/Health/Workout/exercise_profiles.yaml
- ~/Health/Workout/machine_aliases.yaml
- ~/Health/Workout/weekly_reviews.md

Do not rely only on Hermes persistent memory for numeric workout records.

Hermes memory should only remember:
- the workout system exists
- the source-of-truth folder is ~/Health/Workout
- the user prefers machine-based conservative progression

## Input Triggers

Treat these prefixes as workout logging commands:

- workout-memory log:
- gym log:
- gym:

## Input Examples

The user may write messy natural language:

- gym log: sumo squat 7.5kg, 3 set, 15 times, RPE 10
- chess press 28kg 3 set, 15 times for each set
- chest press 28kg 3x15
- chest press 28kg 15 15 15
- อก 28kg 3 เซ็ต เซ็ตละ 15
- lat pull down 35kg 12 12 10
- leg press 80kg 3x12 rpe 8

## Normalization Rules

Always normalize exercise names.

If the user writes a typo or variant, preserve it as an alias.

Examples:

- chess press → Chest Press
- chestpress → Chest Press
- lat pull down → Lat Pulldown
- pull down → Lat Pulldown
- legpress → Leg Press
- dumbell → dumbbell, while preserving the user's typo as an alias
- flys → fly, while preserving the user's variant as an alias

For free-weight movements, normalize to the common equipment + movement name when obvious:

- arnold's dumbell shoulder press → Arnold's Dumbbell Shoulder Press
- arnold's dumbell bicep curls → Arnold's Dumbbell Biceps Curl
- dumbell rear delt flys → Dumbbell Rear Delt Fly
- kettlebell sumo squat → Kettlebell Sumo Squat

Use machine_aliases.yaml first. If no alias exists, infer carefully and mark uncertainty.

## Unit Rules

Use metric units only for workout guidance and progress tracking.

- Record and report weight in kilograms (`weight_kg`). When input is in pounds, store both `weight_lb` and converted `weight_kg`.
- Do not convert kg to lb unless the user explicitly asks for imperial conversion.
- Keep training prescriptions, progression, and 1RM estimates in kg.

### Ambiguous Equipment Weight Markings

When equipment (kettlebells, dumbbells, plates) is marked only with a bare number without units (e.g., "20"):
- Search the manufacturer/brand catalog and product line specifications immediately to determine available lines and standard units (e.g., commercial vs. retail lines).
- Prompt the user to check physical indicators: markings on underside/reverse, weight sequence of adjacent items on the same rack, or testing on a gym scale.
- Never guess or log an unverified unit into `workout_log.jsonl` until physical unit confirmation is established.

## Logging Rules

When the user logs a workout, parse and save:

- date
- exercise
- raw_input
- aliases
- body_parts
- weight_kg
- weight_lb
- sets
- reps
- rpe
- pain
- notes
- cardio-specific fields when present, such as incline, speed_kmh, duration, distance, and average_heart_rate_bpm

For unilateral free-weight movements where the user gives side-specific effort, store RPE as a mapping instead of flattening it:

```yaml
rpe:
  left_arm: 7
  right_arm: 4
```

Also preserve the asymmetry in `notes` and progression. If one side is clearly harder, conservative progression should usually repeat the same load until both sides are controlled and the harder side is no more than RPE 7–8 with no pain. Do not suggest increasing weight when the harder side is already RPE 8+.

For unilateral or independent-handle/side machines (e.g., \"25kg each arm\", \"25kg each side\"):
- Record the single-side load in `weight_kg` (e.g., 25 kg, NOT 50 kg total).
- Store `weight_note: "<X> kg per side / each arm"` to prevent accidental doubling and distorted PR tracking.

If the user says "3 set, 15 times for each set", store:

sets: 3
reps: [15, 15, 15]

If the user says "3x15", store:

sets: 3
reps: [15, 15, 15]

If the user says "12 12 10", store:

sets: 3
reps: [12, 12, 10]

If the user specifies reps and sets with explicit unit markers (e.g., "12rep, 5set" or "3 set, 20 rep"), bind numbers strictly to their unit tokens (`rep`/`reps` vs `set`/`sets`), not by token order:
- "12rep, 5set" → `sets: 5`, `reps: [12, 12, 12, 12, 12]` (do NOT treat the first number as sets)
- "3 set, 20 rep" → `sets: 3`, `reps: [20, 20, 20]`

After appending to `workout_log.jsonl`, verify that the record parses cleanly as JSON and increments the record count before confirming.

Append every workout to workout_log.jsonl.

Update exercise_profiles.yaml with the latest known state for that exercise. When updating exercise_profiles.yaml, upsert the specific exercise entry or regenerate across the full workout_log.jsonl. Never overwrite the profiles file with only the current exercise, which destroys historical exercise profiles.

Never delete or overwrite historical log entries unless the user explicitly asks for correction.

## Record Corrections & Retroactive PRs

When the user corrects an erroneous past record or reports a corrected ceiling/maximum (e.g. \"the past record is wrong, the most I can do is 36kg 3x10\"):
- Locate and amend the erroneous entry in `workout_log.jsonl`, documenting the correction reason and amendment date in `notes`.
- If the date of the user-reported maximum is not specified, do not fabricate a session date. Preserve the latest verified workout under `latest` in `exercise_profiles.yaml`, and store the reported ceiling under `best_known` (with `date: null` and an explanatory note).
- If an erroneous past entry doubled per-side weights (e.g. recording 50 kg for a 25 kg/side movement), adjust it to the single-side load with `weight_note` clarifying the per-side measurement.
- Always verify JSON validity and record count of `workout_log.jsonl` and YAML structure of `exercise_profiles.yaml` before confirming.

## workout_log.jsonl Example

{"date":"2026-07-08","exercise":"Chest Press","raw_input":"chess press 28kg 3 set, 15 times for each set","aliases":["chess press"],"body_parts":["chest","triceps","front delts"],"weight_kg":28,"weight_lb":61.7,"sets":3,"reps":[15,15,15],"rpe":null,"pain":null,"notes":null}

## exercise_profiles.yaml Example

Chest Press:
  latest:
    date: 2026-07-08
    weight_kg: 28
    weight_lb: 61.7
    sets: 3
    reps: [15, 15, 15]
    rpe: null
    pain: null
  aliases:
    - chess press
  body_parts:
    - chest
    - triceps
    - front delts
  progression:
    conservative_next: "Repeat 28 kg for 3x15."
    possible_next: "Try the smallest next machine increment only if form was clean twice."

## Recall Rules

When the user asks a short query like:

- chess press?
- chest press?
- leg press?
- chest today?
- back today?
- next chest press

Search in this order:

1. exact exercise name
2. aliases
3. typo variants
4. body part mapping

Return the latest record from exercise_profiles.yaml.

If the profile is missing or uncertain, search workout_log.jsonl.

## Progression Rules

Be conservative.

If the user completed the same weight and target reps twice with no pain and RPE <= 8, suggest increasing by the smallest available machine increment.

If RPE is missing, recommend repeating the same weight before increasing.

If reps decreased compared with the previous session, suggest staying at the same weight.

If the user reports pain, sharp discomfort, numbness, dizziness, or injury, stop progression advice and recommend stopping that movement and consulting a qualified professional.

Do not diagnose injuries.

Do not suggest aggressive weight jumps.

Do not invent records.

## Logging Reply Format

Only include "Missing useful data" if useful fields (RPE, pain, form) were omitted.

### Strength / Machine Reply Format

Saved.

Exercise:
- Name:
- Weight:
- Sets/Reps:
- RPE:
- Body parts:
- Pain:
- Form:

Next:
- Conservative:
- Progression:

### Cardio Reply Format

Saved.

Workout:
- Exercise:
- Duration:
- Incline:
- Speed:
- Distance:
- Average heart rate:
- Pain:
- Form:

Next:
- Conservative:
- Progression:

## Macro Progress & Goal Review Queries

When the user asks to analyze past records or how to improve toward a goal:

1. Query and aggregate all entries across `workout_log.jsonl` by exercise.
2. Group by exercise category (lower body, upper body, cardio/conditioning).
3. Compute concrete deltas between first and latest sessions (load, sets, reps, RPE).
4. Identify structural bottlenecks:
   - High variety / low frequency (many exercises done only 1–2 times without progressive overload).
   - High RPE clustering (consistently working at RPE 9–10 instead of building volume at RPE 7–8).
   - Pain or fatigue flags (e.g. lower back discomfort on high-impact/stair equipment).
5. Recommend a consolidated routine (e.g. alternating A/B template with fixed machine movements) and double-progression rules.
6. Verify the core objective (e.g., fat loss vs. hypertrophy vs. back resilience) if not specified in the logs, and prompt for target clarification before prescribing specific volume targets.

## Best Records & PR Queries

When the user asks for best records, PRs, or maximum weight per machine/exercise:

1. **Definition & Caveats:** Treat "best" as the highest load logged with completed sets and reps, not a standardized 1RM. Remind that machine settings and cam profiles differ across gyms/brands.
2. **Assisted Movements:** For `Assisted Chin-Up` and `Assisted Dip`, logged weight is *assistance / counterweight*. Always explicitly label it as "assistance" (e.g., "90 lb assistance / 40.8 kg") so it is not confused with added external load.
3. **Keep Variants Distinct:** Preserve distinctions between cable and selectorized machine variants (e.g., `Lat Pulldown` vs `Lat Pulldown Machine`; `Chest Press` vs `Chest Press Machine`) rather than merging weights across different mechanics.
4. **Data Robustness in `workout_log.jsonl`:**
   - `reps` can be a list of ints, a single int, nested lists, or null. Flatten before computing max reps or volume.
   - `rpe` can be an int, null, or a dict for unilateral movements (`{'left_arm': 7, 'right_arm': 4}`). Never assume numeric scalar.
   - Non-loaded exercises (cardio, bodyweight) have `weight_kg: null`.
5. **Deterministic Helper:** Run `python3 ~/.hermes/skills/workout-memory/scripts/query_records.py` to inspect all historical bests without ad-hoc regex/parsing errors.

## Recall Reply Format

Found.

Latest:
- Exercise:
- Weight:
- Sets/Reps:
- Date:
- Body parts:

Next:
- Conservative:
- Progression:

Missing data:
