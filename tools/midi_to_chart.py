"""Convert a single-track MIDI file (Bb trumpet part) into the game's note chart.

Usage:  python midi_to_chart.py part.mid > chart.json
        python midi_to_chart.py part.mid --js      # prints the CHART array to paste into src/index.html

MIDI from MuseScore uses sounding (concert) pitch, so written pitch = midi + 2 for a Bb trumpet.
"""
import json, sys
import mido

def read_notes(path):
    mid = mido.MidiFile(path)
    tpb, t, on, notes = mid.ticks_per_beat, 0, {}, []
    tempo = 500000
    for msg in mid.tracks[0]:
        t += msg.time
        if msg.is_meta and msg.type == "set_tempo":
            tempo = msg.tempo
        elif msg.type == "note_on" and msg.velocity > 0:
            on[msg.note] = t
        elif msg.type in ("note_off", "note_on") and msg.note in on:
            s = on.pop(msg.note)
            notes.append((s / tpb, (t - s) / tpb, msg.note))
    return sorted(notes), 60_000_000 / tempo

if __name__ == "__main__":
    notes, bpm = read_notes(sys.argv[1])
    sec = 60 / bpm
    rows = [[round(b * sec, 3), round(d * sec, 3), n + 2] for b, d, n in notes]
    if "--js" in sys.argv:
        print(json.dumps(rows, separators=(",", ":")))
    else:
        json.dump({"bpm": bpm, "notes": [{"sec": r[0], "durSec": r[1], "written": r[2]} for r in rows]}, sys.stdout, indent=1)
