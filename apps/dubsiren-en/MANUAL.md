# Pyun Pyun Machine

A dub siren. It sounds only while you hold one of the four pads.

**⚠ It can be loud. Turn your device volume down first.**

Manual (version: 2026-11-28)

## 1. Recommended setup

| Item | Recommended |
|---|---|
| Device | A computer (Windows or Mac). On touch screens it also sounds only while a pad is held |
| Browser | Latest Google Chrome or Microsoft Edge. Only Chromium-based browsers have been tested (see "8. Testing status") |
| Screen | On wide screens the three panels sit side by side; on tall screens the two smaller panels go below the main one. Everything scales to fit |
| Listening | Headphones or studio monitors |

Requires the Web Audio API. Older browsers without it will not make sound.

## 2. Screen layout

![Screen](manual_screen.png)

| Area | Contents |
|---|---|
| Top bar | App name and a picture of the current envelope ("3. Play and record") |
| Main panel (TONE) | VOLUME, DECAY, TUNE, the FILTER switch, SWEEP, and the four pads |
| MODULATION panel | Pitch modulation (DEPTH, RATE) |
| ECHO panel | Echo (TIME, FEEDBACK, MIX, ON/OFF) |

## 3. Play and record

| Action | Result |
|---|---|
| Hold one of the four pads (bottom of the main panel) | Sounds while held. At the press, that pad's modulation shape starts from the top and the SWEEP starts moving. The lamp next to TONE lights |
| Release | Fades out over the DECAY time |
| Press the wave symbol above a pad | Selects that pad without sound, so you can set its knobs before playing |
| Knobs | Drag up or down to turn (220 pixels covers the full range). SWEEP snaps near the center (FLAT) |
| Picture buttons next to knobs | Jump to that value (DECAY short/long, SWEEP UP/DOWN/FLAT, RATE slow/medium/fast) |

The picture in the top bar: the white line is the level and the green line is the pitch movement (SWEEP). It is drawn as if the pad were released at the dotted line.

### Recording the sound

Record what you play with your device's screen recording or audio recording. There is no WAV saving.

### Settings are kept

Knob and pad settings are kept in this browser automatically (the same next time you open it). Clearing the browser's site data resets them.

## 4. Per-pad settings

Each of the four pads has its own settings. Selecting a pad shows its settings on the knobs; turning a knob changes the selected pad's settings. The selected pad has a lit frame.

- Per pad: DECAY, TUNE, SWEEP, FILTER switch, DEPTH, RATE
- Shared by all pads: VOLUME and everything in the ECHO panel

| Pad | Modulation shape | Initial settings |
|---|---|---|
| 1 | Smooth up and down (sine) | DECAY 0.17 s, TUNE 269 Hz, SWEEP FLAT, FILTER, DEPTH 1320 cents, RATE 1.34 Hz |
| 2 | Two pitches back and forth (square) | DECAY 0.10 s, TUNE 422 Hz, SWEEP FLAT, FILTER, DEPTH 960 cents, RATE 2.74 Hz |
| 3 | Top to bottom (falling saw) | DECAY 0.27 s, TUNE 313 Hz, SWEEP up (+1296 cents), FILTER+TUNE, DEPTH 1440 cents, RATE 3.48 Hz |
| 4 | Bottom to top (rising saw) | DECAY 0.44 s, TUNE 218 Hz, SWEEP down (−1296 cents), FILTER+TUNE, DEPTH 1680 cents, RATE 0.96 Hz |

## 5. Knobs and switches

Signal flow:

Square-wave oscillator → low-pass filter → gate (while held) → VOLUME → ECHO → output compressor

Modulation moves both the oscillator pitch and the filter (the tone follows the pitch).

### Main panel (TONE)

| Knob | Range | Description |
|---|---|---|
| VOLUME | 0–10 (default 7) | Overall level. Shared by all pads |
| DECAY | SHORT 0.03 s – LONG 4 s | Fade-out time after release. Also sets how fast the SWEEP moves (longer is slower) |
| TUNE | LOW 70 Hz – HIGH 1400 Hz | Oscillator pitch. The filter frequency follows at 5× the pitch (max 18000 Hz) |
| FILTER / FILTER+TUNE | Round button toggles | FILTER: SWEEP moves only the filter (tone changes). FILTER+TUNE: SWEEP also moves the pitch (the classic rising or falling siren) |
| SWEEP | UP +3600 cents – FLAT 0 – DOWN −3600 cents | How far it moves from the press (UP rises, DOWN falls). FLAT in the center does not move |

The filter is a 12 dB/oct low-pass with fixed resonance.

### MODULATION panel

| Knob | Range | Description |
|---|---|---|
| DEPTH | MIN 0 – MAX 2400 cents | Modulation depth. Up to two octaves up and down |
| RATE | SLOW 0.25 Hz – FAST 30 Hz | Modulation speed. The green lamp blinks at this rate. The three picture buttons above set 0.44 Hz, 2.74 Hz and 16.9 Hz |

### ECHO panel (shared by all pads)

| Knob / button | Range | Default | Description |
|---|---|---|---|
| TIME | SLOW 1.0 s – FAST 0.06 s | 0.28 s | Echo spacing. Shorter as you turn right |
| FEEDBACK | 0–10 | 5 | How much it repeats. Fully up, the repeats grow louder (held back by saturation inside the echo) |
| MIX | 0–10 | 4.5 | Echo level |
| ON / OFF | Press to toggle | ON | OFF silences the echo |

Inside the echo the signal passes a low-pass (3500 Hz) for a darker tone, a high-pass (120 Hz) to thin the lows, and light saturation.

## 6. Download version

A version that works without an internet connection.

| File in the zip | Contents |
|---|---|
| `index.html` | The app. This one file is all you need |
| `Pyun_Pyun_Machine_Manual.pdf` | This manual |
| `icon-192.png` `icon-512.png` `manifest.webmanifest` `sw.js` | Used only when hosted on a web server. Not needed locally |

1. **Unzip first**, then open `index.html` in your browser. Opening it without unzipping may not work.
2. Everything else works the same as on the web page. Whether settings are kept depends on the browser (they may not be kept when the file is opened directly).

## 7. Known issues

- **With FEEDBACK fully up, the echo keeps ringing** even after you release the pad. Turn ECHO OFF to stop it.
- **Switching to another tab stops the sound**, even while a pad is held.

## 8. Testing status

Tested on 2026-11-28.

- **Tested on**: Chromium (the engine behind Google Chrome), Linux, automated.
- **Tested**: opening the page offline, pressing and releasing all four pads, selecting pads with the wave symbols, moving every knob, the picture buttons, the FILTER switch, and ECHO ON/OFF. No errors.
- **Not tested**:
  - Listening tests of the sound
  - Safari (Mac, iPhone, iPad), Firefox, real Android devices, and touch input
  - Running on the itch.io page

## 9. About the sound

Every sound is generated in the browser. No recorded samples are used.
