"""Estimate the tempo and start offset of a backing track (MP3/WAV) so the game lines up with it.

Usage:  python analyze_backing_track.py track.mp3        (needs ffmpeg on the PATH)
Prints the best-fit BPM and the time of the first beat. Enter these in the game's
"Backing track speed" and "Backing track starts at" controls.
"""
import subprocess, sys, tempfile, numpy as np, scipy.io.wavfile as wav, scipy.signal as sg

def analyze(path):
    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", "22050", f.name], check=True)
        sr, x = wav.read(f.name)
    x = x.astype(np.float32) / 32768
    _, _, Z = sg.stft(x, sr, nperseg=1024, noverlap=768)
    S = np.log1p(np.abs(Z) * 50); hop = 256 / sr
    flux = np.maximum(0, np.diff(S, axis=1)).sum(0)
    flux = np.maximum(flux - np.convolve(flux, np.ones(20) / 20, "same"), 0)
    tt = (np.arange(len(flux)) + 1) * hop
    def score(bpm, off):
        step = 60 / bpm
        return np.interp(off + np.arange(0, int((tt[-1] - off) / step)) * step, tt, flux).sum()
    best = max((score(b, o), b, o) for b in np.arange(60, 200, 0.5) for o in np.arange(0, 60 / b, 0.004))
    first = np.where(np.abs(x) > 0.01)[0][0] / sr
    return best[1], best[2], first, len(x) / sr

if __name__ == "__main__":
    bpm, off, first, dur = analyze(sys.argv[1])
    print(f"tempo {bpm:.1f} BPM | beat grid offset {off*1000:.0f} ms | first sound {first*1000:.0f} ms | length {dur:.1f} s")
