# Chorus Stack

Chain 1 to 64 choruses in series and hear how far you can stack them before the sound breaks into glitch noise.

**⚠ Raising the stage count or feedback can make it suddenly loud. Turn your device volume down first.**

Manual (version: 2026-11-28)

## 1. Recommended setup

| Item | Recommended |
|---|---|
| Device | A computer (Windows or Mac) |
| Browser | Latest Google Chrome or Microsoft Edge. Only Chromium-based browsers have been tested (see "9. Testing status") |
| Screen | 1000 px wide or more. The modulation view sits to the right of the controls. Below 700 px it moves above them |
| Processing load | More stages means more load (64 stages with 7 waves computes 448 modulators at once). Older devices and phones may drop out |
| Listening | Headphones or studio monitors |

Requires the Web Audio API. Older browsers without it will not make sound.

## 2. Screen layout

![Screen](manual_screen.png)

1. Top: `Play`, `Stop`, `Save WAV` and `Length`, the output waveform, and a status line ("3. Play, stop, record")
2. Source ("4. Source")
3. Controls: grouped controls on the left, the modulation view on the right ("5. Controls", "6. Modulation view")
4. What the controls do (short descriptions)

The modulation view and the `Play` / `Stop` buttons above it stay on screen while you scroll.

## 3. Play, stop, record

| Button | Action |
|---|---|
| `Play` (two places) | Loops the source. Pressing it while playing restarts from the beginning |
| `Stop` (two places) | Stops |

Controls take effect while playing. Changing the stage count, the source or the number of waves rebuilds the sound and restarts it.

### Recording the sound

Record what you play with your device's screen recording or audio recording. This is the intended way to use the sound. Settings reset when you close the page and cannot be saved as text, so record a sound you like right away.

### `Save WAV` (extra feature)

This feature has not been fully tested ("9. Testing status"). If it does not save, or the saved sound seems wrong, record it as described above.

The source plays for the time chosen in `Length`, then the feedback and echo tail is rendered until it fades out. It works without pressing Play. While rendering, the status shows "Rendering…".

| `Length` | How long the source plays |
|---|---|
| `Auto` (default) | With your own audio file loaded, one pass of the file (not looped). Otherwise 10 s |
| `5 s` `10 s` `30 s` | That many seconds. A shorter source is looped |

- The source is faded out over its last 10 ms. The tail is rendered until it drops below −80 dB, then the last 20 ms is faded out.
- The tail is rendered for at most 20 s. If it has not faded by then, the last second is faded out (the status says so). Chorus feedback alone fades within 8 s even at the maximum 95%. Echo feedback at 90% with a 1 s echo time rings for about a minute, so it is cut at 20 s.
- Format: 44.1 kHz, stereo, 16-bit. File name: `chorus<stages>_<date-time>.wav`. Files go wherever your browser saves downloads.
- More stages, more waves and a longer length take longer to render (64 stages, 7 waves, auto sweep on and 30 s took about 50 s in testing).
- Rendering starts the macro auto sweep from the middle of its travel, so its position may differ from what you heard while playing.
- Saving from the itch.io page has not been tested.

## 4. Source

Choose a built-in sound or your own audio file.

| Choice | Sound |
|---|---|
| `Sine wave (single pitch)` | 440 Hz sine (default) |
| `Your own audio file` | Shows a file picker. Once loaded, the file loops (playback starts immediately) |
| `Other sounds` → `Saw-wave chord` | Four saw waves (C3, E3, G3, B3: Cmaj7) |
| `Other sounds` → `Plucked loop` | Short saw notes, eight notes repeating every 0.5 s |
| `Other sounds` → `Noise` | White noise |

- The built-in sounds loop every 4 s.
- If `Your own audio file` is selected but nothing is loaded yet, the sine plays.
- Loaded files stay on your device and are never sent anywhere. Supported formats (WAV, MP3, etc.) depend on the browser.

## 5. Controls

Signal flow:

Source (looped) → chorus stage 1 → stage 2 → … → stage N → Echo → OTT-style (3 bands) → Compressor → Tremolo → Volume → Limiter

One chorus stage: the input is split into a dry signal and a delayed signal. The delay time is modulated by LFO waves, and the two are combined according to `Mix`. Part of the delayed signal is fed back into that stage's delay by the `Feedback` amount.

Controls marked "log" move logarithmically (finer at the low end).

### Modulation

| Control | Range | Default | Description |
|---|---|---|---|
| Stages (`−` `+`) | 1–64 | 8 | Number of choruses in series. One stage is an ordinary chorus. Hold a button to keep changing (after 0.4 s, every 0.09 s) |
| Delay | 3–40 ms (log) | 8.0 ms | Base delay time of the delayed signal |
| Depth | 0–20 ms | 3.0 ms | How many ms the delay time moves up and down. Deeper means more pitch wobble |
| Rate | 0.05–60 Hz (log) | 0.80 Hz | Speed of the modulation wave. At tens of Hz the wobble turns grainy |
| Spread (per-stage variation) | 0–100% | 50% | Sets the four "Spread details" together. With value m: rate = m, depth = m, delay = m × 0.6, phase = m × 2 (each capped at 100%) |

### Spread details

Opens when you click the heading. How far each stage departs from the base values. Each stage's offset (a random number from −1 to +1) is set when the page opens and stays until you press `Re-roll spread`.

| Control | Range | Default | Description |
|---|---|---|---|
| Rate spread | 0–100% | 50% | Per-stage rate. At 100%, 1/4× to 4× the base |
| Depth spread | 0–100% | 50% | Per-stage depth. At 100%, 1/2× to 2× the base |
| Delay spread | 0–100% | 30% | Per-stage delay. At 100%, 1/2× to 2× the base (kept within 1.5–40 ms) |
| Phase spread | 0–100% | 100% | Where each wave starts. Scattered at 100%; at 0% every stage starts moving together in the same direction |

`Re-roll spread`: regenerates every stage's offsets at random. Control values are unchanged.

### Macro

| Control | Range | Default | Description |
|---|---|---|---|
| Macro (moves all stages together) | 0–100% | 50% | Moves rate, depth and delay of every stage at once. 50% keeps the base settings. From 0% to 100%: rate ×1/4 to ×4, depth ×0 to ×2, delay ×1/2 to ×2. Per-stage spread is kept |
| Auto sweep amount | 0–100% | Off | Opens under the heading `Auto-sweep the macro`. Sweeps the macro around its current value with a sine wave. At 100% it travels between 0% and 100%. Below 2% it is off |
| Sweep period | 0.5–30 s (log) | 4.0 s | Time for one full sweep |

### Add modulation waves

`＋ Add a wave` adds a modulation wave (it starts at 0.20 Hz and 4.0 ms). Up to 6 (Wave 2 to Wave 7); the button is disabled at 6. Each wave's `Remove` deletes it.

The delay time follows the sum of the base wave and the added waves. Spread and Macro apply to added waves too.

| Control | Range | Description |
|---|---|---|
| Rate | 0.02–60 Hz (log) | Speed of that wave |
| Depth | 0–20 ms | Depth of that wave |

Layering a slow wave (0.02–2 Hz) and a fast one (a few to tens of Hz) gives tape-like wow and grit at once. If a stage's total depth is larger than its delay, all its waves are scaled down by the same ratio (the note under the modulation view shows the maximum reduction).

### Output

| Control | Range | Default | Description |
|---|---|---|---|
| Feedback | 0–95% | 20% | How much of the delayed signal goes back into that stage's input. Higher sounds metallic; with many stages it sits on the edge of self-oscillation |
| Mix | 0–100% | 50% | Share of the delayed signal in each stage. 0% is dry only (no chorus). 100% is delayed only |
| Volume | 0–100% | 40% | Level before the limiter |

### Echo

Opens when you click the heading. A plain delay after the chorus.

| Control | Range | Default | Description |
|---|---|---|---|
| Echo mix | 0–100% | Off (0%) | Echo level. Below 2% it is off |
| Echo time | 20–1000 ms (log) | 300 ms | Time between repeats |
| Echo feedback | 0–90% | 35% | How much the echo repeats |

### Tremolo

Opens when you click the heading. Moves the volume up and down. It comes after compression, so compression does not flatten it.

| Control | Range | Default | Description |
|---|---|---|---|
| Tremolo depth | 0–100% | Off (0%) | At 100% the volume moves between silence and full. Below 2% it is off |
| Tremolo rate | 0.1–40 Hz (log) | 4.00 Hz | Fast sounds choppy, slow sounds like a swell |

### Compression

Opens when you click the heading. While playing, the compressor's current gain reduction (dB) is shown below it.

| Control | Range | Default | Description |
|---|---|---|---|
| OTT-style (3-band compression) | 0–100% | 40% | Splits the sound at 200 Hz and 2500 Hz into low, mid and high bands, compresses each, and sums them. Threshold 0 to −45 dB, ratio 1:1 to 20:1 (attack 3 ms, release 100 ms). Gives a dense, bright sound. Below 2% it is off. An approximation built from browser compressors, not Ableton Live's OTT itself |
| Compressor amount | 0–100% | 50% | Threshold 0 to −40 dB, ratio 1:1 to 12:1 (knee 12 dB, attack 5 ms, release 150 ms). Below 2% it is off |

A fixed limiter follows the volume (threshold −6 dB, ratio 20:1, attack 2 ms, release 100 ms).

### `Randomize` and `Reset`

| Button | Action |
|---|---|
| `Randomize` | Sets the controls randomly and plays |
| `Reset` | Returns every control to its default and removes all added waves. The source and the per-stage spread offsets are kept |

How `Randomize` works:

- Randomized: stages (1–64), delay, depth, rate, the four spread details, macro, sweep period, feedback, mix, and the rate and depth of added waves. `Spread` is set to the new rate spread value. Per-stage offsets are re-rolled too.
- Not changed (to keep it from getting too loud): volume, compressor amount, OTT-style, auto sweep amount, the three echo controls and the two tremolo controls.

## 6. Modulation view

The view on the right (on top on phones) draws how each stage's delay time moved over the last second. The right edge is "now".

- Number of lines = stages (up to 16 are drawn)
- Wave height = depth, wave density = rate, differences between lines = spread
- Added waves are shown summed

## 7. Download version

A version that works without an internet connection.

| File in the zip | Contents |
|---|---|
| `index.html` | The app. This one file is all you need |
| `Chorus_Stack_Manual.pdf` | This manual |
| `icon-192.png` `icon-512.png` `manifest.webmanifest` `sw.js` | Used only when hosted on a web server. Not needed locally |

1. **Unzip first**, then open `index.html` in your browser (double-click or drag it into the browser). Opening it without unzipping may not work.
2. Everything else works the same as on the web page.

## 8. Known issues

- **Peaks can reach 0 dBFS**: with many stages or high feedback, or after `Randomize`, peaks can reach 0 dBFS (the clipping point). If it is too loud, lower `Volume` or raise `Compressor amount`.
- **Spread offsets are not kept**: per-stage offsets are random each time the page opens, so the same control values can break up differently after a reload.
- **Processing load**: more stages and waves mean more load. If the sound drops out, reduce the stages or waves.

## 9. Testing status

Tested on 2026-11-28.

- **Tested on**: Chromium (the engine behind Google Chrome), Linux, automated. Phone width was checked for layout only, emulated in Chromium.
- **Tested**: every button, every control including added waves (minimum, maximum, middle), 1 and 64 stages, switching sources and loading your own audio file, and starting offline. No errors. WAV saving worked for all four `Length` choices and with different sources and settings, with the correct format and length.
- **Not tested**:
  - Listening tests of the sound (only numbers were checked)
  - Safari (Mac, iPhone, iPad), Firefox, and real Android devices
  - Whether high stage counts drop out on real devices
  - Running on the itch.io page, and saving WAVs from it
  - WAV saving outside Chromium, and whether the saved sound matches what you hear

## 10. About the sound

The built-in sources (sine, chord, plucked loop, noise) are generated in the browser. No recorded samples are used.
