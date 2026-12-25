# ============================================================
#  generate_sounds.py
#  Location: endless_runner/generate_sounds.py
#  Run once:  python generate_sounds.py
#  Creates:   assets/sounds/jump.wav, coin.wav, hit.wav, click.wav, music.wav
# ============================================================

import os
import wave
import struct
import math

SAMPLE_RATE = 44100
SOUND_DIR = os.path.join("assets", "sounds")
os.makedirs(SOUND_DIR, exist_ok=True)


def write_wav(filename, samples):
    """Write mono 16-bit WAV file from list of floats in [-1, 1]."""
    path = os.path.join(SOUND_DIR, filename)
    with wave.open(path, 'w') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for s in samples:
            s = max(-1.0, min(1.0, s))
            frames += struct.pack('<h', int(s * 32767))
        w.writeframes(frames)
    print(f"  [OK] {path}")


def sine(freq, t):
    return math.sin(2 * math.pi * freq * t)


def square(freq, t):
    return 1.0 if math.sin(2 * math.pi * freq * t) >= 0 else -1.0


def triangle(freq, t):
    phase = (freq * t) % 1.0
    return 4 * abs(phase - 0.5) - 1


def envelope(t, attack, decay, length):
    """Simple ADSR-ish envelope."""
    if t < attack:
        return t / attack
    if t < attack + decay:
        return 1.0 - (t - attack) / decay * 0.7
    remaining = length - t
    if remaining < 0.05:
        return max(0, remaining / 0.05) * 0.3
    return 0.3


# ---------------- JUMP: rising sweep ----------------
def make_jump():
    dur = 0.25
    n = int(SAMPLE_RATE * dur)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        freq = 300 + 500 * (t / dur)          # 300 -> 800 Hz sweep
        env = envelope(t, 0.01, 0.1, dur)
        samples.append(sine(freq, t) * env * 0.5)
    write_wav("jump.wav", samples)


# ---------------- COIN: bright two-note ding ----------------
def make_coin():
    dur = 0.3
    n = int(SAMPLE_RATE * dur)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        if t < 0.1:
            freq = 880        # A5
        else:
            freq = 1320       # E6
        env = envelope(t, 0.005, 0.15, dur)
        samples.append((sine(freq, t) + 0.3 * triangle(freq * 2, t)) * env * 0.5)
    write_wav("coin.wav", samples)


# ---------------- HIT: low crunch noise ----------------
def make_hit():
    import random
    random.seed(42)
    dur = 0.45
    n = int(SAMPLE_RATE * dur)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        noise = random.uniform(-1, 1)
        low = sine(90 - 40 * t, t)
        env = max(0, 1 - t / dur) ** 2
        samples.append((noise * 0.4 + low * 0.6) * env * 0.7)
    write_wav("hit.wav", samples)


# ---------------- CLICK: short UI blip ----------------
def make_click():
    dur = 0.08
    n = int(SAMPLE_RATE * dur)
    samples = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = max(0, 1 - t / dur) ** 3
        samples.append(square(1200, t) * env * 0.25)
    write_wav("click.wav", samples)


# ---------------- MUSIC: looping upbeat arpeggio ----------------
def make_music():
    # 8 seconds loop, simple chord progression
    bpm = 120
    beat = 60 / bpm
    notes = [
        (440, 1), (523, 1), (659, 1), (523, 1),   # A minor arpeggio
        (349, 1), (440, 1), (523, 1), (440, 1),   # F major arpeggio
        (392, 1), (494, 1), (587, 1), (494, 1),   # G major arpeggio
        (330, 1), (415, 1), (494, 1), (415, 1),   # E minor arpeggio
    ]
    total_beats = sum(d for _, d in notes)
    dur = total_beats * beat
    n = int(SAMPLE_RATE * dur)
    samples = [0.0] * n

    pos = 0
    for freq, dur_beats in notes:
        note_len = dur_beats * beat
        note_n = int(SAMPLE_RATE * note_len)
        for i in range(note_n):
            t = i / SAMPLE_RATE
            env = envelope(t, 0.01, 0.15, note_len)
            # bass note underneath
            bass = sine(freq / 2, t) * 0.25
            lead = (sine(freq, t) * 0.35 + triangle(freq * 2, t) * 0.1)
            if pos + i < n:
                samples[pos + i] += (lead + bass) * env * 0.35
        pos += note_n

    write_wav("music.wav", samples)


if __name__ == "__main__":
    print("Generating sound effects...")
    make_jump()
    make_coin()
    make_hit()
    make_click()
    make_music()
    print("\nDone! All sounds saved in assets/sounds/")
    print("Now run:  python runner.py")