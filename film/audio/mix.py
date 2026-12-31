# SPDX-License-Identifier: MIT
import json
import pathlib
import re
import subprocess
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

import sys
ROOT=pathlib.Path(__file__).resolve().parent
BASE=ROOT.parent/'build/audio'
MUSIC = BASE / "music"
SFX = BASE / "sfx"
DECODED = SFX / "decoded"
STEMS = SFX / "stems"
MIX = BASE / "mix"
ANALYSIS = BASE / "analysis"

SR = 48000
FPS = 24
DUR = 36.000
N = int(SR * DUR)

SHOTS = [
    (1, "坡顶迎面", 0, 72),
    (2, "赌场跟拍", 72, 144),
    (3, "前轮慢镜", 144, 180),
    (4, "下坡追拍", 180, 264),
    (5, "车载入弯", 264, 336),
    (6, "发夹全景", 336, 384),
    (7, "贴地掠过", 384, 432),
    (8, "隧道侧拍", 432, 516),
    (9, "后视镜", 516, 576),
    (10, "冲出隧道", 576, 648),
    (11, "海港迎面", 648, 696),
    (12, "海港游艇", 696, 756),
    (13, "抽头收尾", 756, 864),
]


def measure_ebur128(path: pathlib.Path):
    proc = subprocess.run(
        ["nice", "-n", "19", "ffmpeg", "-nostats", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    sum_part = proc.stderr.split("Summary:")[-1] if "Summary:" in proc.stderr else proc.stderr
    mi = re.search(r"Integrated loudness:\s*I:\s*([-\d.]+)\s*LUFS", sum_part)
    ml = re.search(r"Loudness range:\s*LRA:\s*([-\d.]+)\s*LU", sum_part)
    mp = re.search(r"True peak:\s*Peak:\s*([-\d.]+)\s*dBFS", sum_part)
    return {
        "I_lufs": float(mi.group(1)) if mi else None,
        "LRA_lu": float(ml.group(1)) if ml else None,
        "TP_dbfs": float(mp.group(1)) if mp else None,
    }


def rms_db(x):
    return float(20.0 * np.log10(np.sqrt(np.mean(x ** 2) + 1e-12) + 1e-12))


def fade_edges(x, fi_s=0.04, fo_s=0.08):
    y = x.copy()
    nfi = min(len(y) // 2, int(round(fi_s * SR)))
    nfo = min(len(y) // 2, int(round(fo_s * SR)))
    if nfi > 0:
        w = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, nfi))
        y[:nfi] *= w[:, None] if y.ndim == 2 else w
    if nfo > 0:
        w = 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, nfo))
        y[-nfo:] *= w[:, None] if y.ndim == 2 else w
    return y


def pan_stereo(mono, pan_arr):
    theta = (np.clip(pan_arr, -1.0, 1.0) + 1.0) * (np.pi / 4.0)
    return np.column_stack([mono * np.cos(theta), mono * np.sin(theta)])


def load_slice(wav_name, start_s, end_s):
    y, sr = sf.read(DECODED / wav_name, dtype="float64")
    assert sr == SR
    if y.ndim == 1:
        y = np.column_stack([y, y])
    return y[int(round(start_s * SR)) : int(round(end_s * SR))].copy()


def pitch_shift_resample(x, ratio):
    n_in = len(x)
    n_out = max(1, int(round(n_in / ratio)))
    idx = np.linspace(0, n_in - 1, n_out)
    out = np.zeros((n_out, x.shape[1]), dtype="float64")
    for ch in range(x.shape[1]):
        out[:, ch] = np.interp(idx, np.arange(n_in), x[:, ch])
    return out


def eq_tilt(x, hp_hz=220.0, lp_hz=12000.0, presence_band=None, presence_gain=0.0):
    sos_hp = butter(2, hp_hz / (SR / 2), btype="highpass", output="sos")
    sos_lp = butter(2, min(SR / 2 - 200, lp_hz) / (SR / 2), btype="lowpass", output="sos")
    out = np.zeros_like(x)
    for ch in range(x.shape[1]):
        s = sosfilt(sos_lp, sosfilt(sos_hp, x[:, ch]))
        if presence_band is not None and abs(presence_gain) > 1e-4:
            f0, f1 = presence_band
            bp = sosfilt(butter(2, [f0 / (SR / 2), min(SR / 2 - 200, f1) / (SR / 2)], btype="bandpass", output="sos"), s)
            s = s + presence_gain * bp
        out[:, ch] = s
    return out


def normalize_clip(x, target_rms=0.20):
    r = np.sqrt(np.mean(x ** 2) + 1e-12)
    return x * (target_rms / max(r, 1e-6))


def place(buf, clip, start_s, gain=1.0):
    i0 = int(round(start_s * SR))
    if i0 >= len(buf) or i0 + len(clip) <= 0:
        return
    a = max(0, i0)
    b = min(len(buf), i0 + len(clip))
    buf[a:b] += clip[a - i0 : b - i0] * gain


def crossfade_concat(clips, xfade_s=1.40):
    out = clips[0].copy()
    nf = int(round(xfade_s * SR))
    for c in clips[1:]:
        n_ol = min(nf, len(out) // 3, len(c) // 3)
        tt = np.linspace(0.0, np.pi / 2.0, n_ol)
        overlap = out[-n_ol:] * np.cos(tt)[:, None] + c[:n_ol] * np.sin(tt)[:, None]
        out = np.vstack([out[:-n_ol], overlap, c[n_ol:]])
    return out


def make_tunnel_ir(dur_s=1.55, rt60_s=1.32, seed=42):
    rng = np.random.default_rng(seed)
    n_ir = int(SR * dur_s)
    ir = np.zeros((n_ir, 2), dtype="float64")
    early_ms = [
        (7.5, 0.65, -0.65), (11.5, 0.58, 0.68), (18.4, 0.48, 0.42),
        (24.0, 0.44, -0.48), (34.5, 0.36, -0.72), (42.0, 0.32, 0.74),
        (56.0, 0.26, 0.32), (72.0, 0.22, -0.32), (94.0, 0.17, 0.50),
        (120.0, 0.13, -0.55),
    ]
    for ms, amp, p in early_ms:
        i = int(SR * ms / 1000.0)
        if i < n_ir:
            th = (p + 1.0) * np.pi / 4.0
            ir[i, 0] += amp * np.cos(th)
            ir[i, 1] += amp * np.sin(th)
    tt = np.arange(n_ir) / SR
    decay = np.exp(-6.9078 * tt / rt60_s)
    sos_lp = butter(2, 5200.0 / (SR / 2), btype="lowpass", output="sos")
    sos_hp = butter(2, 160.0 / (SR / 2), btype="highpass", output="sos")
    ir[:, 0] += sosfilt(sos_hp, sosfilt(sos_lp, rng.standard_normal(n_ir) * decay * 0.22))
    ir[:, 1] += sosfilt(sos_hp, sosfilt(sos_lp, rng.standard_normal(n_ir) * decay * 0.22))
    norm = np.sqrt(np.mean(np.sum(ir ** 2, axis=0)) + 1e-12) * 2.5
    return ir / norm


def apply_tunnel_reverb(sig, ir, wet_env):
    rev_l = fftconvolve(sig[:, 0], ir[:, 0], mode="full")[: len(sig)]
    rev_r = fftconvolve(sig[:, 1], ir[:, 1], mode="full")[: len(sig)]
    rev = np.column_stack([rev_l, rev_r])
    return sig * (1.0 - 0.48 * wet_env[:, None]) + rev * (1.35 * wet_env[:, None])


def apply_slomo_muffle(sig, t):
    sos_lp = butter(4, 950.0 / (SR / 2), btype="lowpass", output="sos")
    muffled = np.column_stack([sosfilt(sos_lp, sig[:, 0]), sosfilt(sos_lp, sig[:, 1])])
    m_env = np.zeros(N, dtype="float64")
    in_m = (t >= 5.98) & (t < 6.04)
    hold_m = (t >= 6.04) & (t < 7.49)
    out_m = (t >= 7.49) & (t < 7.515)
    m_env[in_m] = 0.5 - 0.5 * np.cos(np.pi * (t[in_m] - 5.98) / 0.06)
    m_env[hold_m] = 1.0
    m_env[out_m] = 0.5 + 0.5 * np.cos(np.pi * (t[out_m] - 7.49) / 0.025)
    return sig * (1.0 - m_env[:, None]) + muffled * (0.95 * m_env[:, None])


def synth_kerb_hit(dur_s=0.55, speed_hz=34.0, seed=1):
    rng = np.random.default_rng(seed)
    n = int(SR * dur_s)
    tt = np.arange(n) / SR
    pulses = (0.5 + 0.5 * np.sin(2 * np.pi * speed_hz * tt)) ** 6
    body = np.sin(2 * np.pi * 112.0 * tt + 0.8 * np.sin(2 * np.pi * speed_hz * tt))
    grit = sosfilt(butter(2, [180 / (SR / 2), 1400 / (SR / 2)], "bandpass", output="sos"), rng.standard_normal(n))
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 0.7
    return fade_edges((0.65 * body + 0.45 * grit) * pulses * env, 0.015, 0.04)


def synth_whoosh(dur_s=0.65, peak_frac=0.50, f_lo=260.0, f_hi=2200.0, pan_from=0.92, pan_to=-0.92, seed=1):
    rng = np.random.default_rng(seed)
    n = int(SR * dur_s)
    tt = np.linspace(0, 1, n)
    env = np.exp(-((tt - peak_frac) ** 2) / (2 * 0.16 ** 2))
    noise = rng.standard_normal(n)
    lo = sosfilt(butter(2, [f_lo / (SR / 2), (f_lo * 2.4) / (SR / 2)], "bandpass", output="sos"), noise)
    hi = sosfilt(butter(2, [(f_hi * 0.65) / (SR / 2), min(SR / 2 - 200, f_hi * 1.45) / (SR / 2)], "bandpass", output="sos"), noise)
    mix = (1.0 - env) * lo + env * hi
    out = pan_stereo(mix * env, np.linspace(pan_from, pan_to, n))
    return fade_edges(out / (np.max(np.abs(out)) + 1e-9), 0.018, 0.04)


def make_smooth_lorentzian_pass(wav_name, s0, s1, pitch, center_frame, tau_in=0.145, tau_out=0.105,
                                pan_from=0.95, pan_to=-0.95, hp=240, lp=12500, pb=(2100, 5200), pg=0.45,
                                target_peak_t_offset_in_src=None):
    """
    Physically natural acoustic inverse-distance Doppler pass-by!
      1 / sqrt(1 + (dt / tau)^2)
    With tau_out=0.105s:
      - at dt=0 (peak):       0.0 dB
      - at dt=+0.25s (+6f):  -8.2 dB
      - at dt=+0.50s (+12f): -13.7 dB (exact 12-15 dB smooth tail!)
      - at dt=+0.80s (+19f): -17.7 dB (gradual natural fade!)
    """
    c = load_slice(wav_name, s0, s1)
    c = pitch_shift_resample(c, pitch)
    c = eq_tilt(c, hp, lp, pb, pg)
    c = normalize_clip(c, 0.30)

    center_s = center_frame / FPS
    dur_s = len(c) / SR
    tt = np.arange(len(c)) / SR
    peak_t = (dur_s / 2.0) if target_peak_t_offset_in_src is None else (target_peak_t_offset_in_src / pitch)
    dt = tt - peak_t

    # Flatten internal raw dip softly so the smooth inverse-distance tail shapes the decay naturally!
    w_rms = int(0.08 * SR)
    k = np.ones(w_rms) / w_rms
    local_r = np.sqrt(np.convolve(np.mean(c ** 2, axis=1), k, mode="same") + 1e-8)
    # Only gently lift dips after the peak so tail doesn't abruptly collapse on raw mic dropout
    ref_r = float(np.percentile(local_r, 70))
    comp = np.clip(ref_r / np.maximum(local_r, ref_r * 0.25), 0.7, 2.2)
    mono = np.mean(c, axis=1) * comp

    env = np.where(
        dt <= 0.0,
        1.0 / np.sqrt(1.0 + (dt / tau_in) ** 2),
        1.0 / np.sqrt(1.0 + (dt / tau_out) ** 2),
    )
    # Soft 60ms outer edge fade only at extreme clip boundaries so zero hard cut
    env = fade_edges(env, 0.08, 0.14)
    pan = np.clip(pan_from + (pan_to - pan_from) * (0.5 + dt / 0.65), -1.0, 1.0)
    out = pan_stereo(mono * env, pan)
    return out, center_s - peak_t


def apply_per_shot_gain(raw_sum, m_mono, target_gaps_by_shot):
    gain_db = np.zeros(N, dtype="float64")
    for idx, name, f0, f1 in SHOTS:
        a, b = int(f0 / FPS * SR), int(f1 / FPS * SR)
        m_db = rms_db(m_mono[a:b])
        s_db = rms_db(np.mean(raw_sum[a:b], axis=1))
        gain_db[a:b] = (m_db - target_gaps_by_shot[idx]) - max(s_db, -60.0)
    hop = 480
    gb = gain_db[::hop]
    kb = np.hanning(15); kb /= np.sum(kb)
    gb_sm = np.convolve(np.pad(gb, 7, mode="edge"), kb, mode="valid")
    g_sm = np.interp(np.arange(N), np.arange(len(gb_sm)) * hop, gb_sm)
    return 10.0 ** (g_sm / 20.0)


def main():
    t = np.arange(N) / SR
    ir_tunnel = make_tunnel_ir()

    # Untouched music track!
    music_stem = MIX / "music.wav"
    mm = measure_ebur128(music_stem)
    y_mus, _ = sf.read(music_stem, dtype="float64")
    m_mono = np.mean(y_mus, axis=1)

    # ---- CONTINUOUS SEAMLESS ENGINE BEDS ----
    f_bed = crossfade_concat([
        normalize_clip(eq_tilt(pitch_shift_resample(load_slice("150337.wav", 40.7, 55.2), 1.05), 250, 10500, (1800, 4600), 0.35), 0.22),
        normalize_clip(eq_tilt(pitch_shift_resample(load_slice("150337.wav", 24.3, 39.0), 1.04), 250, 10500, (1800, 4600), 0.35), 0.22),
        normalize_clip(eq_tilt(pitch_shift_resample(load_slice("150337.wav", 57.6, 68.6), 1.05), 250, 10500, (1800, 4600), 0.35), 0.22),
        normalize_clip(eq_tilt(pitch_shift_resample(load_slice("150337.wav", 42.0, 52.0), 1.06), 250, 10500, (1800, 4600), 0.35), 0.22),
    ], xfade_s=1.40)[:N]
    r_bed = crossfade_concat([
        normalize_clip(eq_tilt(pitch_shift_resample(load_slice("150338.wav", 9.0, 23.0), 1.02), 220, 8800, (700, 1600), 0.45), 0.20),
        normalize_clip(eq_tilt(pitch_shift_resample(load_slice("150338.wav", 24.0, 38.0), 1.03), 220, 8800, (700, 1600), 0.45), 0.20),
        normalize_clip(eq_tilt(pitch_shift_resample(load_slice("150338.wav", 12.0, 26.0), 1.01), 220, 8800, (700, 1600), 0.45), 0.20),
    ], xfade_s=1.40)[:N]
    f_bed = 0.65 * f_bed + 0.35 * pan_stereo(np.mean(f_bed, axis=1), np.full(N, -0.22))
    r_bed = 0.65 * r_bed + 0.35 * pan_stereo(np.mean(r_bed, axis=1), np.full(N, 0.25))

    # FIX #2: NO over-aggressive dip before f405! Keep hairpin low-rev bed alive across 348-408f (~-28 to -31 dB)!
    kb_d = np.hanning(int(0.08 * SR)); kb_d /= np.sum(kb_d)
    r_bed_s12 = np.ones(N, dtype="float64")
    r_bed_s12[(t >= 28.8) & (t <= 31.6)] = 0.62
    r_bed_s12 = np.convolve(r_bed_s12, kb_d, mode="same")
    r_bed *= r_bed_s12[:, None]

    # Gentle dip ONLY softly inside f405-434 (0.45 instead of 0.16) so engines NEVER stall or cut out!
    bed_duck_s7 = np.ones(N, dtype="float64")
    bed_duck_s7[(t >= 404 / FPS) & (t <= 433 / FPS)] = 0.42
    bed_duck_s7 = np.convolve(bed_duck_s7, kb_d, mode="same")
    f_bed *= bed_duck_s7[:, None]
    r_bed *= bed_duck_s7[:, None]

    # ---- HERO LAYERS ----
    f_hero = np.zeros((N, 2), dtype="float64")
    r_hero = np.zeros((N, 2), dtype="float64")

    def add_hero(buf, wav, s0, s1, at_s, pitch, gain, fi, fo, hp=240, lp=12500, pb=(2100, 5200), pg=0.45, pan_curve=None):
        c = load_slice(wav, s0, s1)
        c = pitch_shift_resample(c, pitch)
        c = eq_tilt(c, hp, lp, pb, pg)
        if pan_curve is not None:
            p0, p1 = pan_curve
            c = pan_stereo(np.mean(c, axis=1), np.linspace(p0, p1, len(c)))
        c = fade_edges(normalize_clip(c, 0.28), fi, fo)
        place(buf, c, at_s, gain)

    # FIX #3: Shot 1 (0-71f = 0.000-2.958s): monotonic relentless charge from far -> CAMERA IMPACT at f66-71 (-22 to -24 dB)!
    # Use rising section of p3_40.4..43.6 (peaks strongly near 42.5-42.7s), shaped with smooth exponential approach!
    f_s1 = eq_tilt(pitch_shift_resample(load_slice("150337.wav", 40.3, 43.6), 1.07), 240, 12500, (2100, 5200), 0.45)
    f_s1 = normalize_clip(f_s1, 0.30)[: int(3.05 * SR)]
    tt_s1 = np.arange(len(f_s1)) / SR
    # Smooth rising envelope: -14 dB at f0 -> 0 dB at f66-71 (2.75-2.96s), clean tiny cut-off on f72
    s1_env = 10.0 ** (np.interp(tt_s1, [0.0, 1.0, 2.0, 2.50, 2.75, 2.96, 3.04], [-14.0, -9.5, -5.0, -2.0, 0.0, 0.2, -6.0]) / 20.0)
    # Level raw internal dips so rise is truly monotonic
    wr = int(0.10 * SR)
    lr = np.sqrt(np.convolve(np.mean(f_s1 ** 2, axis=1), np.ones(wr)/wr, mode="same") + 1e-8)
    rr = float(np.percentile(lr, 70))
    f_s1_m = np.mean(f_s1, axis=1) * np.clip(rr / np.maximum(lr, rr * 0.35), 0.65, 2.0) * s1_env
    place(f_hero, pan_stereo(f_s1_m, np.linspace(0.18, -0.25, len(f_s1_m))), 0.00, gain=1.85)

    r_s1 = eq_tilt(pitch_shift_resample(load_slice("128611.wav", 1.8, 5.2), 1.08), 220, 9500, (800, 1800), 0.50)
    r_s1 = normalize_clip(r_s1, 0.26)[: int(3.05 * SR)]
    tt_r1 = np.arange(len(r_s1)) / SR
    r1_env = 10.0 ** (np.interp(tt_r1, [0.0, 1.2, 2.2, 2.75, 2.96, 3.04], [-15.0, -10.5, -5.5, -0.5, 0.0, -6.0]) / 20.0)
    lrr = np.sqrt(np.convolve(np.mean(r_s1 ** 2, axis=1), np.ones(wr)/wr, mode="same") + 1e-8)
    rrr = float(np.percentile(lrr, 70))
    r_s1_m = np.mean(r_s1, axis=1) * np.clip(rrr / np.maximum(lrr, rrr * 0.35), 0.65, 2.0) * r1_env
    place(r_hero, pan_stereo(r_s1_m, np.linspace(-0.18, 0.28, len(r_s1_m))), 0.00, gain=1.25)

    # Shot 4 (180-263f = 7.50-11.00s): strong downhill acceleration (UNTOUCHED)
    add_hero(f_hero, "150337.wav", 33.2, 37.2, 7.48, 1.06, 1.15, 0.03, 0.30, pan_curve=(-0.18, -0.10))
    add_hero(r_hero, "150338.wav", 10.5, 14.5, 7.55, 1.02, 0.88, 0.04, 0.30, 210, 9200, (700, 1650), 0.50, pan_curve=(0.18, 0.12))

    # Shot 5-6 (264-383f = 11.00-16.00s): Hairpin downshift & low-rev cornering + FIX #2 continuous low-rev floor into f405!
    add_hero(f_hero, "150337.wav", 24.3, 28.8, 10.95, 1.04, 1.15, 0.15, 0.38, pan_curve=(-0.15, 0.10))
    add_hero(r_hero, "150337.wav", 57.6, 61.9, 11.55, 1.01, 0.92, 0.15, 0.38, 210, 9200, (700, 1650), 0.55, pan_curve=(0.20, -0.12))
    # Continuous low-rev burble/throttle bridge spanning f350-f408 (14.58-17.00s) right around -28 to -31 dB!
    add_hero(f_hero, "150337.wav", 26.0, 28.9, 14.60, 0.99, 0.56, 0.25, 0.35, hp=210, lp=7800, pb=(900, 2200), pg=0.35, pan_curve=(-0.10, 0.55))
    add_hero(r_hero, "150338.wav", 14.0, 16.9, 14.70, 0.98, 0.54, 0.25, 0.35, hp=200, lp=7200, pb=(700, 1650), pg=0.45, pan_curve=(0.15, 0.45))

    # FIX #1: Shot 7 (384-431f) — SMOOTH inverse-distance Doppler pass-by with natural 12-frame (-12 to -15 dB) receding tail!
    # Peaks stay EXACTLY at f412 (F05) and f424 (R01)!
    f_pass, f_start = make_smooth_lorentzian_pass(
        "150337.wav", 77.30, 81.10, pitch=1.08, center_frame=412.0,
        tau_in=0.145, tau_out=0.105, pan_from=0.95, pan_to=-0.95,
        hp=240, lp=12500, pb=(2100, 5200), pg=0.45, target_peak_t_offset_in_src=1.60,
    )
    place(f_hero, f_pass, f_start, gain=2.05)

    r_pass, r_start = make_smooth_lorentzian_pass(
        "150337.wav", 29.20, 32.80, pitch=1.03, center_frame=424.0,
        tau_in=0.145, tau_out=0.105, pan_from=0.95, pan_to=-0.95,
        hp=210, lp=9500, pb=(750, 1700), pg=0.55, target_peak_t_offset_in_src=1.60,
    )
    place(r_hero, r_pass, r_start, gain=1.85)

    # Shot 8-9-10 dark tunnel (432-607f = 18.00-25.33s) (UNTOUCHED)
    add_hero(f_hero, "181187.wav", 6.15, 13.65, 18.00, 1.07, 1.32, 0.25, 0.35, pan_curve=(-0.15, -0.10))
    add_hero(r_hero, "150338.wav", 24.0, 32.2, 18.05, 1.03, 1.02, 0.25, 0.35, 210, 9200, (700, 1650), 0.50, pan_curve=(0.20, 0.10))

    # Shot 10 daylight breakout (f608-622) (UNTOUCHED)
    add_hero(f_hero, "150337.wav", 77.7, 81.9, 25.15, 1.08, 1.40, 0.08, 0.45, pan_curve=(-0.18, 0.12))
    add_hero(r_hero, "150337.wav", 29.2, 33.4, 25.35, 1.04, 1.10, 0.08, 0.45, 210, 9200, (700, 1650), 0.55, pan_curve=(0.22, -0.12))

    # Shot 11-12 Harbour & Yacht: F05 #5 clearly IN FRONT (UNTOUCHED)
    add_hero(f_hero, "150337.wav", 40.9, 44.5, 27.25, 1.06, 1.25, 0.25, 0.35, pan_curve=(-0.22, -0.10))
    add_hero(f_hero, "150337.wav", 41.0, 44.0, 29.00, 1.07, 1.40, 0.18, 0.35, pan_curve=(-0.18, -0.08))
    add_hero(r_hero, "150338.wav", 12.0, 17.0, 27.10, 1.01, 0.42, 0.25, 0.40, 210, 8800, (680, 1550), 0.45, pan_curve=(0.25, 0.18))

    # Shot 13 slipstream pull-out (UNTOUCHED)
    add_hero(f_hero, "150337.wav", 40.8, 44.2, 32.20, 1.09, 1.38, 0.18, 0.45, pan_curve=(-0.38, -0.25))
    add_hero(r_hero, "150337.wav", 78.0, 81.4, 32.33, 1.03, 1.32, 0.15, 0.50, 210, 9500, (750, 1700), 0.55, pan_curve=(0.55, 0.25))

    car5 = 0.48 * f_bed + 0.92 * f_hero
    car1 = 0.42 * r_bed + 0.85 * r_hero

    # Keep Shot 3 slow-mo muffle & Shot 8-10 tunnel reverb IDENTICAL to v2!
    car5 = apply_slomo_muffle(car5, t)
    car1 = apply_slomo_muffle(car1, t)

    tunnel_wet = np.zeros(N, dtype="float64")
    in_m = (t >= 17.85) & (t < 18.25)
    hold_m = (t >= 18.25) & (t < 25.333)
    out_m = (t >= 25.333) & (t < 25.92)
    tunnel_wet[in_m] = 0.5 - 0.5 * np.cos(np.pi * (t[in_m] - 17.85) / 0.40)
    tunnel_wet[hold_m] = np.linspace(0.85, 1.0, int(np.sum(hold_m)))
    tunnel_wet[out_m] = 0.5 + 0.5 * np.cos(np.pi * (t[out_m] - 25.333) / 0.587)
    car5 = apply_tunnel_reverb(car5, ir_tunnel, tunnel_wet)
    car1 = apply_tunnel_reverb(car1, ir_tunnel, tunnel_wet)

    # Supporting stems
    kerb = np.zeros((N, 2), dtype="float64")
    place(kerb, pan_stereo(synth_kerb_hit(0.45, 24.0, 12), np.linspace(-0.2, 0.15, int(SR * 0.45))), 13.80, 0.85)
    place(kerb, pan_stereo(synth_kerb_hit(0.42, 26.0, 13), np.linspace(0.25, -0.1, int(SR * 0.42))), 15.10, 0.65)
    place(kerb, pan_stereo(synth_kerb_hit(0.35, 40.0, 14), np.linspace(0.7, -0.7, int(SR * 0.35))), 17.02, 0.40)
    place(kerb, pan_stereo(synth_kerb_hit(0.45, 36.0, 15), np.linspace(-0.3, 0.3, int(SR * 0.45))), 28.10, 0.55)

    whoosh = np.zeros((N, 2), dtype="float64")
    place(whoosh, synth_whoosh(0.80, 0.78, 260, 2300, 0.25, -0.35, seed=20), 2.25, 0.90)  # hits right at f66-71!
    place(whoosh, synth_whoosh(0.65, 0.50, 300, 2500, 0.92, -0.92, seed=21), 16.84, 0.72)  # smooth f412!
    place(whoosh, synth_whoosh(0.65, 0.50, 280, 2300, 0.92, -0.92, seed=22), 17.34, 0.68)  # smooth f424!
    place(whoosh, synth_whoosh(0.95, 0.55, 160, 950, -0.3, 0.3, seed=23), 17.75, 0.45)
    place(whoosh, synth_whoosh(0.90, 0.35, 320, 2600, -0.3, 0.3, seed=24), 25.45, 0.95)
    place(whoosh, synth_whoosh(0.85, 0.45, 300, 2200, 0.4, -0.2, seed=25), 32.85, 0.82)

    amb = np.zeros((N, 2), dtype="float64")
    harbor = normalize_clip(load_slice("254130.wav", 0.0, 26.8), 0.14)
    h_full = np.vstack([harbor, harbor[: N - len(harbor) + int(SR * 1.5)]])[:N]
    h_full = eq_tilt(h_full, 160.0, 4800.0)
    h_env = np.interp(t, [0.0, 5.5, 17.6, 18.2, 25.2, 26.2, 31.5, 36.0], [0.22, 0.15, 0.10, 0.02, 0.02, 0.42, 0.52, 0.55])
    amb += h_full * h_env[:, None]
    crowd = fade_edges(normalize_clip(load_slice("348978.wav", 0.0, 7.2), 0.16), 0.45, 0.95)
    crowd = eq_tilt(crowd, 280.0, 2700.0)
    place(amb, crowd, 25.40, gain=0.22)

    raw_sum = car5 + car1 + 0.38 * kerb + 0.44 * whoosh + 0.25 * amb

    # Preserve v2 exact shot gains (trim S08/S09 slightly <= 1.0 dB from v2 to keep >= 8.0 LU!)
    base_targets = {
        1: 11.4,   # f66-71 hits -22 to -24 dB!
        2: 11.9,   # identical to v2 (~12.0)
        3: 17.5,   # identical to v2 (~17.5)
        4: 9.8,    # identical to v2 (~9.8)
        5: 11.1,   # identical to v2 (~11.1)
        6: 11.7,   # identical to v2 (~11.7)
        7: 9.3,    # smooth natural Doppler tails + f360-405 bed!
        8: 5.5,    # within 4-6 dB (v2 was 5.30)
        9: 5.4,    # within 4-6 dB (v2 was 5.16)
        10: 7.2,   # identical to v2 (~7.2)
        11: 11.7,  # identical to v2 (~11.7)
        12: 11.4,  # identical to v2 (~11.4)
        13: 12.2,  # identical to v2 (~12.2)
    }

    g_curve = apply_per_shot_gain(raw_sum, m_mono, base_targets)

    # Smooth monotonic Shot 1 ramp: f0 ~ -36 dB -> f36 ~ -30 dB -> f66-71 ~ -22.5..-23.8 dB!
    s1_b = int(72 / FPS * SR)
    s1_t = t[:s1_b]
    ramp_db = np.interp(s1_t, [0.0, 0.8, 1.5, 2.2, 2.75, 2.98], [-3.2, -1.8, -0.5, 0.5, 1.2, 1.6])
    g_curve[:s1_b] *= 10.0 ** (ramp_db / 20.0)
    tr_m = (t >= 2.98) & (t < 3.08)
    g_curve[tr_m] = np.interp(t[tr_m], [2.98, 3.08], [g_curve[int(2.98*SR)], g_curve[int(3.08*SR)]])

    # Gentle floor lift across f360-405 (15.0-16.88s) ONLY gently so SFX stays in [-28, -31] dB
    lift_db = np.zeros(N, dtype="float64")
    lift_m = (t >= 15.0) & (t <= 16.9)
    lift_db[lift_m] = 0.8 * np.sin(np.pi * (t[lift_m] - 15.0) / 1.9)
    g_curve *= 10.0 ** (lift_db / 20.0)

    g_curve *= fade_edges(np.ones(N), 0.03, 0.72)

    # Check global EBU R128 floor >= 8.0 LU
    shaped = raw_sum * g_curve[:, None]
    tmp_s = ANALYSIS / "_tmp_sfx_final_v3.wav"
    sf.write(tmp_s, np.clip(shaped, -0.99, 0.99), SR, subtype="PCM_24")
    ms0 = measure_ebur128(tmp_s)
    gap0 = mm["I_lufs"] - ms0["I_lufs"]
    print(f"Pre-check: music={mm['I_lufs']} sfx={ms0['I_lufs']} GAP={gap0:.2f} LU")
    trim_db = 0.0
    if gap0 < 8.05:
        trim_db = gap0 - 8.15
        g_curve *= 10.0 ** (trim_db / 20.0)
        shaped = raw_sum * g_curve[:, None]
        sf.write(tmp_s, np.clip(shaped, -0.99, 0.99), SR, subtype="PCM_24")
        print(f"Applied global floor trim: {trim_db:+.2f} dB")

    sfx_stem = MIX / "effects.wav"
    subprocess.run(["cp", str(tmp_s), str(sfx_stem)], check=True)
    tmp_s.unlink(missing_ok=True)
    ms = measure_ebur128(sfx_stem)

    # Save aligned v3 stems
    v3_stems = {
        "01.wav": car5 * g_curve[:, None],
        "02.wav": car1 * g_curve[:, None],
        "03.wav": 0.38 * kerb * g_curve[:, None],
        "04.wav": 0.44 * whoosh * g_curve[:, None],
        "05.wav": 0.25 * amb * g_curve[:, None],
    }
    stem_stats = {}
    for fn, arr in v3_stems.items():
        p = STEMS / fn
        sf.write(p, np.clip(arr, -0.99, 0.99), SR, subtype="PCM_24")
        stem_stats[fn] = measure_ebur128(p)

    # Combine with untouched music track!
    mix_wav = MIX / "mix.wav"
    subprocess.run([
        "nice", "-n", "19", "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(music_stem), "-i", str(sfx_stem),
        "-filter_complex", "[0:a][1:a]amix=inputs=2:normalize=0:duration=first,aresample=192000,alimiter=limit=-1.5dB:attack=5:release=50:level=false,aresample=48000[out]",
        "-map", "[out]", "-c:a", "pcm_s24le", str(mix_wav),
    ], check=True)
    mx = measure_ebur128(mix_wav)

    mix_m4a = MIX / "mix.m4a"
    subprocess.run([
        "nice", "-n", "19", "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(mix_wav), "-c:a", "aac", "-b:a", "256k", "-ar", "48000", str(mix_m4a),
    ], check=True)
    maac = measure_ebur128(mix_m4a)

    # ---- VERIFY ----
    ys, _ = sf.read(sfx_stem, dtype="float64")
    sm = np.mean(ys, axis=1)
    f1m = np.mean(np.clip(v3_stems["01.wav"], -0.99, 0.99), axis=1)
    f2m = np.mean(np.clip(v3_stems["02.wav"], -0.99, 0.99), axis=1)

    shot_rows = []
    print("\n=== PER-SHOT TABLE (v3) ===")
    for idx, name, f0, f1 in SHOTS:
        a, b = int(f0 / FPS * SR), int(f1 / FPS * SR)
        dm, ds, df1, df2 = rms_db(m_mono[a:b]), rms_db(sm[a:b]), rms_db(f1m[a:b]), rms_db(f2m[a:b])
        shot_rows.append({
            "shot": idx, "name": name, "frames": f"{f0}-{f1-1}",
            "music_db": round(dm, 2), "sfx_db": round(ds, 2), "gap_db": round(dm - ds, 2),
            "car5_db": round(df1, 2), "car1_db": round(df2, 2),
        })
        print(f"  S{idx:02d} {name:4s} ({f0:3d}-{f1-1:3d}f): M={dm:6.2f}  S={ds:6.2f}  GAP={dm-ds:5.2f}  | #5={df1:6.2f}  #1={df2:6.2f}")

    def dump_3f(title, start_f, end_f):
        print(f"\n=== {title} (frames {start_f}-{end_f}, 3-frame steps) ===")
        rows = []
        for f0 in range(start_f, end_f, 3):
            f1 = f0 + 3
            a, b = int(f0 / FPS * SR), int(f1 / FPS * SR)
            ds, df1, df2 = rms_db(sm[a:b]), rms_db(f1m[a:b]), rms_db(f2m[a:b])
            rows.append({"frames": f"{f0}-{f1-1}", "time": f"{f0/FPS:.3f}-{f1/FPS:.3f}s", "sfx_db": round(ds, 2), "car5_db": round(df1, 2), "car1_db": round(df2, 2)})
            print(f"  f{f0:3d}-{f1-1:3d} ({f0/FPS:6.3f}-{f1/FPS:6.3f}s): SFX={ds:6.2f} dB | #5={df1:6.2f} dB | #1={df2:6.2f} dB")
        return rows

    rows_0_84 = dump_3f("SHOT 1 CHARGE", 0, 84)
    rows_348_444 = dump_3f("SHOT 6 TAIL -> SHOT 7 PASS -> TUNNEL", 348, 444)

    gap_i = round(mm["I_lufs"] - ms["I_lufs"], 2)
    print(f"\nSUMMARY: music={mm['I_lufs']} LUFS | sfx={ms['I_lufs']} LUFS | GAP={gap_i} LU | WAV I={mx['I_lufs']} TP={mx['TP_dbfs']} | AAC I={maac['I_lufs']} TP={maac['TP_dbfs']}")

    rep = {
        "music_stem": music_stem.name,
        "sfx_stem": sfx_stem.name,
        "mix_wav": mix_wav.name,
        "mix_m4a": mix_m4a.name,

        "trim_db_applied": round(trim_db, 3),
        "music_ebur128": mm,
        "sfx_ebur128": ms,
        "gap_I_lu": gap_i,
        "mix_wav_ebur128": mx,
        "mix_m4a_ebur128": maac,
        "stem_stats": stem_stats,
        "per_shot_13": shot_rows,
        "table_0_84_3f": rows_0_84,
        "table_348_444_3f": rows_348_444,
    }
    (ANALYSIS / "final_v3_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    for d in [MIX,ANALYSIS,STEMS,DECODED]:d.mkdir(parents=True,exist_ok=True)
    for source in (ROOT/'sources').glob('*.mp3'):
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(source),'-ar','48000','-ac','2','-c:a','pcm_s24le',str(DECODED/(source.stem+'.wav'))],check=True)
    if len(sys.argv)==1:
        print('Six effects decoded. Supply a licensed 36 s stereo WAV for the music-dependent mix.')
        sys.exit()
    y,sr=sf.read(sys.argv[1],dtype='float64')
    assert sr==SR and y.shape==(N,2)
    t=np.arange(N)/SR
    db=np.zeros(N)
    a=(t>=18)&(t<19);b=(t>=19)&(t<23.8);c=(t>=23.8)&(t<24)
    db[a]=-1.1*(1-np.cos(np.pi*(t[a]-18)))
    db[b]=-2.2-.8*(t[b]-19)/4.8
    db[c]=-1.5*(1+np.cos(np.pi*(t[c]-23.8)/.2))
    auto=MIX/'auto.wav'
    sf.write(auto,y*10**(db[:,None]/20),SR,subtype='PCM_24')
    gain=-14.5-measure_ebur128(auto)['I_lufs']
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(auto),'-af',f'volume={gain:.3f}dB','-c:a','pcm_s24le',str(MIX/'music.wav')],check=True)
    main()
