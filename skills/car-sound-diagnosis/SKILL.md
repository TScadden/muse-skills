---
name: car-sound-diagnosis
description: Diagnose what is wrong with a car from a short sound recording alone: measure the recording (spectrogram, click timing, periodicity), characterize the sound, rank likely faults from a sound-to-fault table with the audible evidence for each, flag the sounds that mean do not drive, then build an interactive 3D model of the assembly with the suspect part highlighted and pulsing in sync with the clicks in the actual recording. Use when the user shares a recording of a car noise and asks what it is, or wants a second opinion before going to a shop.
---

# Car Sound Diagnosis

Mechanics have always started by listening. This skill does the same thing on purpose: take a short recording of the noise, measure it before forming any opinion, rank the faults that make that exact sound, and finish with an interactive 3D model that marks the part to replace and pulses in time with the clicks from the recording itself.

The output is a second opinion, never a verdict. Every diagnosis ships as a ranked list: best guess, the audible evidence for it, the runner-up, and the one test that separates them.

## Step 1: Get a usable recording

A bad recording produces a confident wrong answer, so check the input first.

- **Length:** 10 to 30 seconds of the noise actually happening. Under 5 seconds of the fault sound is not enough to measure rhythm.
- **Placement:** phone near the source and out of the wind: by the front wheel for driveline clicks, under the open hood for engine sounds, inside the cabin for speed-linked hums. State where it was held; placement changes what the recording proves.
- **Capture the conditions, because the trigger is half the diagnosis.** Ask (or note from the user's message) what the car is doing when the noise happens:
  - Turning, and which direction? Straight line only?
  - Braking, accelerating, coasting, or idling?
  - Cold start only, or all the time?
  - Does the rate follow wheel speed (faster as the car speeds up) or engine RPM (faster as the engine revs in place)?
- If the recording is wind, road roar, or music with a hint of the noise under it, say so plainly and ask for a retake with the protocol above instead of diagnosing mush.

## Step 2: Measure before opining

Run the numbers first; every claim in the report must cite one of these measurements.

1. **File facts:** `ffprobe` for duration, sample rate, channels. Convert a working copy to mono WAV with `ffmpeg` if needed.
2. **Spectrogram:** render one (`ffmpeg` `showspectrumpic`, or Python with scipy/librosa) and actually look at it. Note the dominant bands: deep thumps live under ~200 Hz, bearing hum is a steady mid band, squeals are thin high lines (2 to 6 kHz), clicks are vertical spikes across the spectrum.
3. **Periodicity:** run onset/click detection (librosa onset detection, or a simple envelope threshold in numpy) and extract:
   - The click or pulse timestamps (keep them; step 6 syncs the 3D model to them).
   - The rate: events per second, and whether the rate is steady, rising, or irregular.
   - Whether the rate scales with wheel speed or RPM, using the user's conditions from step 1.
4. **Band energy:** rough share of energy in low (<300 Hz), mid (300 Hz to 2 kHz), and high (>2 kHz) bands. This separates knocks from squeals when the ear is unsure.

Save the measurements and the spectrogram image next to the recording; the report links them as evidence.

## Step 3: Characterize the sound

Write a one-paragraph sound profile from the measurements plus a listening pass:

- **Class:** click, knock, squeal, whine, grind, rattle, hiss, hum, clunk, tick.
- **Pattern:** continuous, periodic (give the measured rate), or one-off per event (per turn, per bump, per brake press).
- **Trigger:** the conditions from step 1.
- **Character:** metallic or soft, sharp or dull, steady or wandering in pitch.

## Step 4: Rank the faults

Match the profile against the sound-to-fault table. Rank by how much of the profile each fault explains, and name the evidence for and against each candidate.

| Sound profile | Likely fault | Discriminating test |
|---|---|---|
| Rhythmic clicking, rate follows wheel speed, sharper in turns | Worn outer CV joint (the clicking side is usually the loaded side in the turn) | Record a slow full-lock turn each way; the bad side clicks harder |
| Clicking only in turns, one direction | CV joint on that side | Same test; compare left vs right lock |
| Hum or growl that swells with speed and changes when swerving | Wheel bearing | Swerve gently at speed: loading the bad bearing makes it louder |
| High squeal under braking | Brake wear indicators | Noise stops the moment braking stops; inspect pad thickness |
| Grinding under braking | Pads worn through, rotor damage | Do not keep driving on it; inspect now |
| Squeal at cold start or when accessories kick on | Serpentine belt or tensioner | Squeal pitch jumps with A/C or steering load; inspect belt for glaze and cracks |
| Whine that tracks RPM and changes at steering lock | Power steering pump | Whine peaks at full lock; check fluid level first |
| Whine that tracks RPM in all conditions | Alternator bearings | Whine follows revs in neutral, unchanged by steering |
| Deep knock tracking RPM, worse under load | Rod or main bearing | Stop. This is the do-not-drive case; a mechanic confirms with a stethoscope and oil inspection |
| Rapid ticking at idle, tracks RPM | Lifter or valve train tick, or an exhaust leak tick | Exhaust tick is louder cold and fades warm; lifter tick persists |
| Single clunk over bumps or on steering input | Ball joint, sway bar link, or strut mount | Bounce test and a visual inspection for play |
| Rattle at idle from underneath | Heat shield, exhaust hanger, or catalytic converter substrate | Rattle changes when the exhaust is tapped cold |
| Grind or zing right at startup | Starter pinion not engaging or disengaging | Happens only during cranking, never while driving |
| Chatter or squeal as the clutch engages (manual) | Throw-out (release) bearing | Noise changes with clutch pedal pressed vs released at idle |

Rules for the ranking:

- Present the top guess and at least one runner-up, each with its evidence and the discriminating test. The reference demo for this workflow got 5 of 6 cars right, and the miss was its second guess; a ranked list is the honest format.
- A fault that explains the trigger conditions beats a fault that only matches the sound class.
- If nothing in the table fits the measured profile, say that and describe the sound back precisely instead of forcing a match.

## Step 5: Safety gates

Say these plainly, before the ranked list, whenever they apply:

- **Do not drive on it:** deep engine knock, grinding brakes, steering or suspension clunks at speed, any noise that arrived with a warning light or a change in how the car steers, stops, or holds the road.
- **Drive gently to a shop:** bearing hums, CV clicking, belt squeal.
- **Monitor:** faint ticks and rattles with no change in behavior, with a named recheck point.

The skill's answer never replaces hands on the car. Close every report by naming what a mechanic would do to confirm the top guess.

## Step 6: Build the interactive 3D model

This is the step that makes the diagnosis land: the user sees their own car's problem.

1. Build a small interactive 3D viewer of the relevant assembly (front axle and CV joints, a brake corner, the belt drive, the steering rack) with Three.js in a web page or artifact, or as a Blender scene when a render is wanted instead. Schematic and labeled beats photoreal: clean shapes, part labels, orbit controls.
2. Highlight the suspect part in a warning color and name it, with the runner-up part in a dimmer highlight if it sits in the same assembly.
3. **Sync the highlight to the recording:** pulse the suspect part's highlight on the click timestamps measured in step 2 (loop the pattern at the measured rate), and put a play button for the actual recording beside it, so the user hears the click at the same moment the part flashes.
4. Add a one-line caption under the model: the top guess and the discriminating test.

## Step 7: The report

Deliver in this order:

1. **Safety line** if step 5 fired.
2. **Best guess:** the fault, the part, and a plain confidence (strong, moderate, or weak match) tied to the measurements.
3. **Evidence:** the sound profile, the spectrogram, and the measured rate and trigger fit.
4. **Runner-up(s):** each with the test that separates it from the top guess.
5. **Next step:** the discriminating test the user can do, or what the shop will check.
6. **The 3D model link**, synced to their recording.

If OBD trouble codes are available from a scanner or the car's app, list them after the sound verdict as separate evidence. A code can support or complicate the sound diagnosis; it never silently replaces it.

## Hard rules

- **Measure first.** No diagnosis from vibes: if the periodicity and band numbers were not run, the report says the diagnosis is unmeasured.
- **Never invent a measurement.** Rates, timestamps, and bands come from the tools, or they do not appear.
- **Audio-only honesty.** State what the recording cannot prove (exact side, exact part variant) instead of filling gaps with confidence.
- **Ranked, always.** A single certain answer is a failure of this skill, not a success.
- **Safety outranks cleverness.** A red-flag sound gets the do-not-drive line even when the diagnosis is uncertain.
