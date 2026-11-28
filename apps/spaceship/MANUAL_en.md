# Spaceship Synth

A synthesizer shaped like a spaceship cockpit. Play it from the keyboard, the mission audio buttons, or auto play.

**⚠ It can be loud. Turn your device volume down first.**

Manual (version: 2026-11-28)

## 1. Recommended setup

| Item | Recommended |
|---|---|
| Device | A computer (Windows or Mac). The computer keyboard can play the keys |
| Browser | Latest Google Chrome or Microsoft Edge. Only Chromium-based browsers have been tested (see "10. Testing status") |
| Screen | A wide screen is easiest. On narrow screens the control panels stack vertically |
| Listening | Headphones or studio monitors |

Requires the Web Audio API. Older browsers without it will not make sound.

## 2. Screen layout

![Screen](manual_screen.png)

| Area | Contents |
|---|---|
| Window (top) | The view, VOL, status lamps, waveform, and the mission audio panel (opened with the emblem at top right) |
| SYSTEM panel | Sound controls (OSC, OSC2, FM, FILTER, ENVELOPE, ECHO) and RANDOM |
| SEQUENCE panel | The auto play pattern (a grid) |
| Small line at the bottom | Font and icon credits |
| Bottom of the screen | Keyboard and octave buttons |

Window colors: green = things you operate (volume, AUTO, mission audio buttons). Blue = status only (lamps, waveform). Yellow/red = warnings (ECHO, OVL, FX).

## 3. Play and record

| Action | Result |
|---|---|
| Keyboard at the bottom | Sounds while held. Slide across the keys while holding to move between notes |
| Computer keyboard | White keys A S D F G H J K, black keys W E T Y U |
| `◀ OCT-` `OCT+ ▶` | Shift the keyboard one octave down or up |
| VOL (left of the window) | Overall volume |

### Recording the sound

Record what you play with your device's screen recording or audio recording. There is no WAV saving.

### Settings are not kept

Closing or reloading the page resets the controls and the mission audio settings.

## 4. Mission audio

Press the emblem at the top right of the window to open the MISSION AUDIO panel. Pressing a button closes the panel; it also closes after 4 seconds without input.

| Button | Sound |
|---|---|
| `LASER` | Laser |
| `WARP` | Warp (strength set by the WARP FM knob) |
| `ALERT` | Alarm |
| `COMMS` | Communications |
| `THRUST` | Thrusters |
| `SONAR` | Sonar |

- Each press toggles ON / OFF. Pressing another button switches to it.
- When ON, the keyboard takes that sound and its pattern appears in SEQUENCE.
- Hold a button (about 0.5 s) to show that sound's settings on the knobs (the button shows EDIT). Moving a knob then changes only that sound (your own settings and the other mission sounds are unchanged). Turning it OFF returns the knobs to your own settings.
- While mission audio is OFF, the knobs (PITCH SWP and so on) are your own settings.
- Buttons are green when OFF and blink when ON.

### Auto play (AUTOPILOT and AUTO)

| Switch | Action |
|---|---|
| `AUTOPILOT` | When ON, turning on a mission sound plays its pattern automatically |
| `AUTO` lever | Your own auto play: `OFF`, `DRONE` (a steady pitch; playing a key changes it), `ARP` (cycles through a chord; pressing new keys replaces it), `SEQ` (plays the SEQUENCE pattern) |

Combinations:

- Mission audio OFF + AUTO on SEQ → your own pattern (MY PATTERN) plays.
- Mission audio ON + AUTOPILOT ON → that mission sound's pattern plays.
- Mission audio ON + AUTOPILOT OFF → only the sound changes. With AUTO on SEQ, the displayed pattern plays.
- Turning AUTOPILOT off does not clear the pattern shown in SEQUENCE.
- DRONE and ARP play independently of the SEQUENCE pattern. Their speed and range are RATE and ARP SPAN in the SEQUENCE panel.

## 5. Controls (SYSTEM)

Drag a knob up or down to turn it. Double-click to reset it to its default. Controls marked "log" move logarithmically (finer at the low end). The small text under each knob is a short description.

### OSC (oscillators)

| Control | Range | Default | Description |
|---|---|---|---|
| Wave (1st and 2nd) | SIN, TRI, SAW, SQR | SAW, SAW | Waveform. Top row is the 1st oscillator, bottom row the 2nd |
| OSC2 MIX | 0–100% | OFF | Level of the 2nd oscillator |
| DETUNE | 0–50 cents | 12 cents | Detune of the 2nd oscillator |
| SUB | 0–100% | OFF | Adds a tone one octave down |
| WARP FM | 0–2000 | 400 | FM depth |
| FM RATIO | ×0.5–×8 | ×2 | FM frequency ratio |
| PITCH SWP | ↓3 to ↑3 oct | OFF | Pitch slide from the moment a note starts |
| NOISE | 0–100% | OFF | Mixes in noise |
| WOBBLE | 0–100% | OFF | Wobble in the sound |

### FILTER (low-pass)

| Control | Range | Default | Description |
|---|---|---|---|
| CUTOFF | 80–12000 Hz (log) | 2400 Hz | Cuts above this frequency |
| RESO | 0.1–25 | 4.0 | Emphasis at the cutoff |
| F-ENV | 0–6 | OFF | How far the filter opens at the start of a note |
| F-DEC | 0.02–3 s (log) | 0.40 s | Time for the filter to close again |

### ENVELOPE

| Control | Range | Default | Description |
|---|---|---|---|
| ATK | 0.001–2 s (log) | 0.01 s | Time to reach full level |
| DEC | 0.01–3 s (log) | 1.00 s | Time to fall from full level to the SUS level |
| SUS | 0–100% | 100% | Level while held |
| REL | 0.01–4 s (log) | 0.40 s | Time to fade after release |

### ECHO

| Control | Range | Default | Description |
|---|---|---|---|
| TIME | 0.05–1.2 s | 0.35 s | Echo spacing |
| FDBK | 0–90% | 35% | How much it repeats |
| MIX | 0–100% | 25% | Echo level |

### RANDOM

1. Press the cover to open it (it closes after 6 seconds).
2. Press the button inside to set the controls randomly.
3. Choose the scope: `VOICE` (sound), `FX` (filter and echo) or `ALL` (both). Default is ALL.
4. `↩ UNDO` restores the settings from before the last randomize (one step).

## 6. SEQUENCE (auto play pattern)

Press grid cells to add or remove notes. Horizontal is steps (time), vertical is pitch. Cells joined horizontally make a longer note.

| Control | Range | Default | Description |
|---|---|---|---|
| RATE | 1–20 steps/s (log) | 6.0 | Speed of ARP and SEQ |
| ARP SPAN | 1–3 oct | 2 | Range used by ARP |
| Scale | MINOR PENTA, MAJOR PENTA, MINOR, MAJOR, RYUKYU, CHROMATIC | MINOR PENTA | Notes on the grid rows |
| OCT | 1, 2, 3 | 2 | Vertical range of the grid (octaves) |
| STEP | 8, 16, 32 | 16 | Length of the grid |
| `🗑 CLEAR` | — | — | Clears every cell |
| `↩ RESET` | — | — | Restores the pattern and range settings to their initial state |

Your own pattern and each mission sound keep separate range settings.

## 7. The view

The planet and lights move with the sound (the view itself makes no sound).

| Sound / control | View |
|---|---|
| Waveform | The planet's stripes take the shape of the chosen wave |
| Pitch | Higher notes spin the planet faster |
| CUTOFF | Color of the whole view (low = dark amber, high = bright teal). Closing it adds haze |
| RESO | Raising it makes the planet's rim glow |
| FM RATIO | Fineness of the stripes |
| F-ENV, F-DEC | How the haze clears at the start of a note |
| DETUNE | The planet shifts sideways and leaves a shadow (the OSC2 planet too) |
| OSC2 MIX | A small second planet fades in with the level |
| SUB | Shadow on the lower side of the planet |
| PITCH SWP | Length of the star streaks |
| NOISE | Grain over the view |
| WOBBLE | Ripple along the planet's rim |
| ATK, DEC, SUS, REL | Rise and tail of the glow around the planet |
| ECHO | Number and spacing of the satellites |
| RATE, ARP SPAN | Speed and number of the auto play rings |

## 8. Download version

A version that works without an internet connection.

| File in the zip | Contents |
|---|---|
| `index.html` | The app. This one file is all you need (fonts and icons are inside) |
| `Spaceship_Synth_Manual.pdf` | This manual |
| `宇宙船シンセ_操作マニュアル.pdf` | The Japanese version of this manual |
| `icon-192.png` `icon-512.png` `manifest.webmanifest` `sw.js` | Used only when hosted on a web server. Not needed locally |

1. **Unzip first**, then open `index.html` in your browser. Opening it without unzipping may not work.
2. Everything else works the same as on the web page.

## 9. Known issues

- **Switching to another window stops held notes** (so keys do not get stuck).

## 10. Testing status

Tested on 2026-11-28.

- **Tested on**: Chromium (the engine behind Google Chrome), Linux, automated.
- **Tested**: opening the page offline, the on-screen and computer keyboards, octave buttons, all six mission sounds ON/OFF and long-press, AUTOPILOT, the AUTO lever, every knob, RANDOM and UNDO, and SEQUENCE cells, CLEAR and RESET. No errors.
- **Not tested**:
  - Listening tests of the sound
  - Safari (Mac, iPhone, iPad), Firefox, real Android devices, and touch input
  - Running on the itch.io page

## 11. Credits

- Every sound is generated in the browser. No recorded samples are used.
- Font: Orbitron (SIL Open Font License 1.1).
- Icons: game-icons.net (CC BY 3.0). Icons made by Lorc (laser-blast, vortex, radar-sweep), Delapouite (rocket-thruster, radio-tower), Skoll (siren). Available on game-icons.net.
