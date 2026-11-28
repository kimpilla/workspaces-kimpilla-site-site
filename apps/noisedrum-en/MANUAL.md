# Noise Drum

Make drum sounds from white noise alone.

**⚠ It can be loud. Turn your device volume down first.**

Manual (version: 2026-11-28)

## 1. Recommended setup

| Item | Recommended |
|---|---|
| Device | A computer (Windows or Mac). Keyboard shortcuts (Space, Esc) are available |
| Browser | Latest Google Chrome or Microsoft Edge. Only Chromium-based browsers have been tested (see "8. Testing status") |
| Screen | 800 px wide or more is easiest. The layout also works at phone width (390 px) |
| Listening | Headphones or studio monitors. The low end of the kick (around 55 Hz) is barely audible on laptop or phone speakers |

Requires the Web Audio API. Older browsers without it will not make sound.

## 2. Screen layout

![Screen](manual_screen.png)

From top to bottom. The buttons and waveform at the top stay on screen while you scroll.

1. Play, Stop and Save buttons, and the waveform ("3. Play, stop, record")
2. Presets and `Randomize` ("4. Presets")
3. Controls ("5. Controls")
4. Save and load settings as text ("6. Keep settings as text")
5. What the controls do (short descriptions)

## 3. Play, stop, record

| Button / key | Action |
|---|---|
| `▶ Play` / Space | Plays the current settings once. Sounds the moment you press it. Pressing again layers the hits. Space does not work while typing in the text box |
| `■ Stop` / Esc | Fades out everything that is playing within 30 ms |
| Waveform | Redrawn every time a control moves, showing the sound you will hear |

### Recording the sound

Record what you play with your device's screen recording or audio recording. This is the intended way to use the sound.

### `Save WAV` (extra feature)

Saves one hit with the current settings as a WAV file. This feature has not been fully tested ("8. Testing status"). If it does not save, or the saved sound seems wrong, record it as described above.

- Format: 44.1 kHz, mono, 16-bit. File name: `noisedrum_<date-time>.wav`.
- Files go wherever your browser saves downloads (usually the Downloads folder).
- After saving, the waveform shows the saved sound itself.
- Saving from the itch.io page has not been tested.

## 4. Presets

Pick a preset (clap, snare, hi-hat, kick) and reshape it with the controls.

| Button | Action |
|---|---|
| `Raw noise` | Unprocessed noise. This is the state when the app opens |
| `Clap` `Snare` `Hi-hat` `Kick` | Loads the preset and plays it once. Every control is replaced with the preset value |
| `Randomize` | Stops the current sound, sets the controls randomly and plays |

How `Randomize` works:

- Randomized: every control in Envelope, Filter (type is one of low-pass, band-pass, high-pass), Drive and EQ. Hold is set to 0 seven times out of ten, to keep it drum-like and short.
- Not changed: the two compressor controls and the four extra sine controls.
- `Volume` is set automatically so that the loudest 50 ms right after the hit is about −20 dB (about as loud as the presets).

### Preset values

Controls not listed are the same as the defaults in every preset (attack 1 ms, retrigger 1, sweep 0, drive 0%, band 2 0 dB, compressor 0%, sine 0%).

| Control | Raw noise | Clap | Snare | Hi-hat | Kick |
|---|---|---|---|---|---|
| Hold | 1.50 s | 0 | 0 | 0 | 0 |
| Decay | 0.05 s | 0.18 s | 0.12 s | 0.06 s | 0.20 s |
| Retrigger | 1 | 4 | 1 | 1 | 1 |
| Filter | None | None | Band-pass 800 Hz, 0.8 | High-pass 8000 Hz, 1.0 | Low-pass 300 Hz, 0.7 |
| Sweep | 0 | 0 | 0 | 0 | 1.5 oct |
| Drive | 0% | 60% | 20% | 30% | 0% |
| Band 1 | 0 dB | 1300 Hz +12 dB Q1.5 | 900 Hz +6 dB Q1.0 | 10000 Hz +18 dB Q0.7 | 55 Hz +24 dB Q1.2 |
| Band 2 | 0 dB | 0 dB | 0 dB | 0 dB | 100 Hz +9 dB Q0.5 |
| Compressor | 0% | 0% | 0% | 0% | 85%, attack 15 ms |
| Volume | 17% | 10% | 31% | 10% | 57% |

The preset volumes are matched so they sound about equally loud (the hi-hat a little quieter).

### How the presets are built

Each one starts from `Raw noise` with `Hold` at 0 (attack 1 ms) and is set up in this order. You can follow the same steps to build your own.

**Clap**
1. Leave the filter at `None`. Set `Decay` to 0.18 s.
2. Set `Retrigger` to 4. It re-triggers every 11 ms for the clap's flam.
3. Set `Drive` to 60%.
4. Set `Band 1` to 1300 Hz, +12 dB, Q1.5.
5. Set `Volume` to 10%.

**Snare**
1. Set the filter to `Band-pass`, `Cutoff` 800 Hz, `Resonance` 0.8 to keep only the mids.
2. Set `Decay` to 0.12 s.
3. Set `Drive` to 20%.
4. Set `Band 1` to 900 Hz, +6 dB, Q1.0.
5. Set `Volume` to 31%.

**Hi-hat**
1. Set the filter to `High-pass`, `Cutoff` 8000 Hz, `Resonance` 1.0 to keep only the highs.
2. Set `Decay` to 0.06 s.
3. Set `Drive` to 30%.
4. Set `Band 1` to 10000 Hz, +18 dB, Q0.7.
5. Set `Volume` to 10%.

**Kick**
1. Set the filter to `Low-pass`, `Cutoff` 300 Hz, `Resonance` 0.7 to keep only the lows.
2. Set `Sweep` to 1.5 oct. The filter opens only at the hit, giving the attack.
3. Set `Decay` to 0.20 s.
4. Set `Band 1` to 55 Hz, +24 dB, Q1.2. Boosting the low end of the noise creates the low body.
5. Set `Band 2` to 100 Hz, +9 dB, Q0.5 for a gentle lift around 100 Hz.
6. Set `Compressor amount` to 85% and `Compressor attack` to 15 ms. The slow attack lets the transient through.
7. Set `Volume` to 57%.

## 5. Controls

Signal flow:

Noise → Filter (sweep) → Envelope (retrigger) → Drive → EQ band 1 → EQ band 2 → Compressor → Volume

When the extra sine is used, it is added just before Drive (it bypasses the filter and envelope and has its own envelope). Sound length = attack + hold + decay + retriggers × 11 ms + 0.15 s margin.

Controls marked "log" move logarithmically (finer at the low end). Defaults are the values when the app opens (the `Raw noise` state).

### Envelope

| Control | Range | Default | Description |
|---|---|---|---|
| Attack | 1–100 ms (log) | 1 ms | Time from silence to full level. Shorter is sharper |
| Hold | 0–3 s | 1.50 s | Time spent at full level. At 0 it starts fading as soon as it reaches full level |
| Decay | 0.01–2 s (log) | 0.05 s | Time from full level to near silence (−60 dB). Short for hi-hats, longer for cymbal or snare tails |
| Retrigger (hits) | 1–6 | 1 | Number of re-triggers, 11 ms apart. Only the last one follows Hold and Decay. Gives a clap its flam |

### Filter

| Control | Range | Default | Description |
|---|---|---|---|
| Type | None, Low-pass, Band-pass, High-pass | None | With `None`, the three controls below have no effect |
| Cutoff | 40–20000 Hz (log) | 2000 Hz | Low-pass cuts above it, high-pass cuts below it, band-pass keeps the area around it |
| Resonance | 0.1–20 (log) | 1.0 | Emphasis at the cutoff (Q). Higher gives a whistling, pitched quality. With band-pass, it narrows the band |
| Sweep | 0–4 oct | 0 | At the hit, raises the cutoff to cutoff × 2^sweep (max 20000 Hz) and brings it back over 80 ms (or hold + decay if shorter). Adds attack |

### Drive

| Control | Range | Default | Description |
|---|---|---|---|
| Drive | 0–100% | 0% | Squashes the waveform (tanh soft clipping, 2× oversampling). 0% passes through. Higher is dirtier and sounds louder |

### EQ (2 bands)

Band 1 and band 2 work the same way (peaking EQ). Band 2 follows band 1.

| Control | Range | Default | Description |
|---|---|---|---|
| Band 1 freq | 30–16000 Hz (log) | 1000 Hz | Frequency of the peak (or dip) |
| Band 1 gain | −24 to +24 dB | 0 dB | Positive boosts, negative cuts. 0 dB does nothing |
| Band 1 Q (lower = wider) | Q 0.3–10 (log) | Q 1.0 | Higher makes a narrower, sharper peak |
| Band 2 freq | 30–16000 Hz (log) | 100 Hz | Same as band 1 |
| Band 2 gain | −24 to +24 dB | 0 dB | Same as band 1 |
| Band 2 Q (lower = wider) | Q 0.3–10 (log) | Q 1.0 | Same as band 1 |

### Compressor

| Control | Range | Default | Description |
|---|---|---|---|
| Compressor amount | 0–100% | 0% | Moves threshold (0 to −50 dB) and ratio (1:1 to 12:1) together. 0% passes through. Knee 6 dB and release 150 ms are fixed |
| Compressor attack | 1–50 ms (log) | 3.0 ms | Time before compression starts. Slower lets the transient through for more punch |

### Volume

| Control | Range | Default | Description |
|---|---|---|---|
| Volume | 0–400% | 17% | Final level. There is no limiter, so it clips easily above 100% |

### Extra: add a sine wave

Opens when you click the heading. Not normally used (every preset leaves it at 0%). Use it when you want a low body that noise alone cannot give.

| Control | Range | Default | Description |
|---|---|---|---|
| Sine level | 0–100% | 0% | At 0% the sine is silent |
| Sine pitch | 30–800 Hz (log) | 60 Hz | The pitch it settles at |
| Sine drop (start pitch ÷ end pitch) | ×1–×12 | ×4.0 | Start pitch = pitch × drop. It falls to the pitch over 120 ms (or the decay, if shorter) |
| Sine decay | 0.02–2 s (log) | 0.30 s | Time for the sine to fade. Its attack follows `Attack` above |

## 6. Keep settings as text

Closing or reloading the page resets the controls. To keep settings, save them as text.

| Button | Action |
|---|---|
| `Export` | Writes the current settings (every control and the filter type) into the box as text |
| `Copy` | Copies the text in the box (exports first if it is empty). On devices where copying is blocked, the text is selected instead; long-press to copy |
| `Load` | Restores settings from text pasted into the box. Out-of-range values are clamped. If it cannot be read, a message says so |

## 7. Download version

A version that works without an internet connection.

| File in the zip | Contents |
|---|---|
| `index.html` | The app. This one file is all you need |
| `Noise_Drum_Manual.pdf` | This manual |
| `icon-192.png` `icon-512.png` `manifest.webmanifest` `sw.js` | Used only when hosted on a web server. Not needed locally |

1. **Unzip first**, then open `index.html` in your browser (double-click or drag it into the browser). Opening it without unzipping may not work.
2. Everything else works the same as on the web page.

## 8. Testing status

Tested on 2026-11-28.

- **Tested on**: Chromium (the engine behind Google Chrome), Linux, automated. Phone width was checked for layout only, emulated in Chromium.
- **Tested**: every button and key, every control (minimum, maximum, middle), all five presets, `Randomize`, exporting and loading settings as text, and starting offline. No errors. WAV saving worked for all five presets and for `Randomize`, with the correct format.
- **Not tested**:
  - Listening tests of the sound (only waveforms and numbers were checked)
  - Safari (Mac, iPhone, iPad), Firefox, and real Android devices
  - Running on the itch.io page, and saving WAVs from it
  - WAV saving outside Chromium, and whether the saved sound matches what you hear

## 9. Known issues

- **Clipping**: there is no limiter, so too much `Volume` clips. With every control at maximum, the output reached 0 dBFS. `Randomize` sets the volume automatically, so it does not get that loud.
- **Every hit is slightly different**: the noise is regenerated each time, so the waveform differs a little even with the same settings.
- **Waveform display**: the waveform uses the same processing as playback, but because the noise is regenerated, fine details differ from what you actually hear.

## 10. About the sound

Every sound is generated in the browser. No recorded samples are used.
