# Trumpet Run

A browser game you play with a real trumpet. The microphone detects your pitch and moves a winged
character up and down through thornvine gates that scroll in time with a backing track. Each gate's
opening sits at the height of the next note of the melody, so playing the tune carries you through.
Built for a human computer interaction class (Whitman College).

![Gameplay](docs/img/gameplay.png)

## Run it
1. Open `src/index.html` in Chrome (double-click works). Allow the microphone.
2. Use wired headphones so the backing track stays out of the microphone.
3. Optional: choose a backing track (MP3 or WAV) of the piece at 120 BPM. Set "Backing track speed" and
   "Backing track starts at" to match it (`tools/analyze_backing_track.py` measures both).
4. Press Start. Esc or the corner button stops; controls come back. "Watch replay" replays your run and
   "Download results (CSV)" saves one row per note for analysis.

`src/tuner.html` is the earlier pitch tester used to tune the detector (shows the written Bb-trumpet note).

## How it works
| Part | What it does |
|---|---|
| Pitch detection | YIN autocorrelation on the mic signal; attack frames skipped; 2-frame confirmation; octave jumps need 4 frames; light smoothing inside a note |
| Note chart | `CHART` in `src/index.html`: `[start s, duration s, written pitch]`. Built from the trumpet 1 MIDI by `tools/midi_to_chart.py` |
| Gates | Gap height = scoring tolerance (wide 1.5, normal 1, tight 0.5 semitones), like a tunnel in the steering law |
| Scoring | A note is a hit if you are inside the gap for at least half of it, after a short attack allowance |
| Timing controls | Tempo (50-100%), backing track speed and start offset, input lag, hint line, sound effects |
| Replay | Records the pitch against chart time; replays with pause and click-to-seek |

## Tools
```
pip install -r tools/requirements.txt
python tools/midi_to_chart.py part.mid --js          # CHART array for src/index.html
python tools/analyze_backing_track.py track.mp3      # tempo and start offset
```

## Credits
Composition: Koji Kondo. Trumpet arrangement and backing track: Mihai Sorohan Trumpet Lessons (not included
in this repo). Font: Cinzel Decorative (SIL OFL 1.1). Audio and MIDI files are git-ignored.
