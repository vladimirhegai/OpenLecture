r"""Verify and write the ELEC 221 final formula sheet (frontend/src/components/circuitsSheetData.ts).

The text lives in sheet_content.py (page 1 = §2–§7 DC to RLC, page 2 = §8–§12 AC; each section a recipe
followed by its own examples).
This script checks every number in Python (ODE checks for RLC, complex numbers for AC) and validates
every schematic with open_lecture.schematic.topology().

Run from repo root:
    .venv/Scripts/python.exe scripts/notes221/final/build_sheet.py
"""
import cmath
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'notes221'))

from open_lecture import schematic as _schematic  # noqa: E402
from lib221 import near  # noqa: E402

OUT_TS = os.path.join(ROOT, 'frontend', 'src', 'components', 'circuitsSheetData.ts')


def par(*rs):
    return 1 / sum(1 / r for r in rs)


def pol(mag, deg_val):
    return cmath.rect(mag, math.radians(deg_val))


def deg(z):
    return math.degrees(cmath.phase(z))


def check_ode_2nd(a, w0, xf, fn, t_vals=(0.0, 1e-4, 5e-4, 1e-3, 2e-3)):
    for t in t_vals:
        h = max(1e-7, 1e-5 / max(w0, a, 1.0))
        x = fn(t)
        xp = (fn(t + h) - fn(t - h)) / (2 * h)
        xpp = (fn(t + h) - 2 * x + fn(t - h)) / (h * h)
        res = xpp + 2 * a * xp + (w0 ** 2) * (x - xf)
        scale = max(abs(xpp), abs(2 * a * xp), abs((w0 ** 2) * (x - xf)), 1.0)
        assert abs(res) < 1e-4 * scale, f'ODE mismatch at t={t}: res={res}, scale={scale}'


# ==============================================================================
# PYTHON VERIFICATION OF ALL EXAMPLES (A .. J)
# ==============================================================================

# --- DC & Transients (A..F) ---
near(12 / 6, 2.0); near(-24 + 16 + 8, 0.0)                                   # A-1
near(24 / (2 + par(6, 12)), 4.0)                                             # A-2
near(1.5 + par(6, 12), 5.5); near(22 / 5.5, 4.0)                             # A-3
near((2 * 3 + 3 * 6 + 6 * 2) / 2, 18.0)                                      # A-4
near(12 * par(20e3, 60e3) / (20e3 + par(20e3, 60e3)), 36 / 7)                # A-5
near((8 - 6) / 3 + 8 / 6 - 2, 0.0)                                           # B-1
near(12 - 6, 6.0); near(-6 + 12 / 4 + 6 / 2, 0.0)                            # B-2
near(-3 + 36 / 4 + (36 - 48) / 2, 0.0); near((48 - 36) / 2 + 48 / 4 - 18, 0) # B-3
near((20 - 15) / 5 + 20 / 10 - 3, 0.0)                                       # B-4
near(-12 + 2 * 2.4 + 4 * (2.4 - 0.6), 0.0)                                   # C-1
near(4 * (2 - 3) + 6 * 2 - 8, 0.0)                                           # C-2
near(2 - (-1), 3.0); near(-14 + 2 * (-1) + 8 * 2, 0.0)                       # C-3
near(-18 + 3 * 3 + 2 * 3 + 2 * (3 - 1.5), 0.0)                               # C-4
near(24 * 12 / 18, 16.0); near(par(6, 12) + 2, 6.0)                          # D-1
near(9 / 6, 1.5)                                                             # D-2
near(12 + 2, 14.0)                                                           # D-3
near(16 ** 2 / (4 * 6), 32 / 3); near((32 / 3) / (24 ** 2 / 10.8), 0.20)     # D-4
near(1 - 3, -2.0); near(par(4, 12), 3.0)                                     # D-5
near(7.2 + 4.8, 12.0)                                                        # D-6
near(5e3 * 2e-6 * 1e3, 10.0)                                                 # E-3
near(1 - math.exp(-3), 0.9502, rel=1e-3)                                     # E-4
v10_e5 = 20 * (1 - math.exp(-1)); near(v10_e5 * math.exp(-1), 4.651, rel=1e-3)  # E-5
near(2e-3 / math.log(2) * 1e3, 2.885, rel=1e-3)                              # E-7
# RLC ODE checks (F-2..F-8)
check_ode_2nd(1250, 1000, 0, lambda t: -4 * math.exp(-500 * t) + 16 * math.exp(-2000 * t))
check_ode_2nd(800, 1000, 30, lambda t: 30 - math.exp(-800 * t) * (30 * math.cos(600 * t) + 40 * math.sin(600 * t)))
check_ode_2nd(600, 1000, 0, lambda t: 1.25 * math.exp(-600 * t) * math.sin(800 * t))
check_ode_2nd(1000, 1000, 24, lambda t: 24 - (24 + 24000 * t) * math.exp(-1000 * t))
t_f6 = math.atan(600 / 800) / 600; near(t_f6 * 1e3, 1.0725, rel=1e-3)
near(50 * math.exp(-800 * t_f6) * math.sin(600 * t_f6), 12.72, rel=1e-3)
check_ode_2nd(600, 1000, 20, lambda t: 20 - math.exp(-600 * t) * (10 * math.cos(800 * t) + 7.5 * math.sin(800 * t)))

# --- AC Phasors & Impedance (G-1 .. G-3) ---
# G-1: 10 sin(100t + 30°) - 20 cos(100t + 0°)
# sin(100t+30°) = cos(100t - 60°) -> 10∠-60° = 5 - j8.660
# Subtract 20∠0° -> -15 - j8.660 (a < 0 -> Quadrant III, add 180°!)
# |z| = sqrt(225 + 75) = 17.32, angle = atan(-8.66/-15) - 180° = -150°!
z_g1 = pol(10, -60) - pol(20, 0)
near(abs(z_g1), 17.32, rel=1e-3); near(deg(z_g1), -150.0, rel=1e-3)

# G-2: Sawtooth 0 -> 12 A over T -> I_rms = 12/sqrt(3) = 6.928 A
near(12 / math.sqrt(3), 6.928, rel=1e-3)

# G-3: L = 10 mH, i = 2 cos(500t + 20°) A -> Z_L = j5 Ω -> V = j5*(2∠20°) = 10∠110° V.
# C from V=20∠0°, I=0.5∠90° at ω=1000 -> Z_C = -j40 Ω -> C = 1/(1000*40) = 25 μF.
v_g3 = 5j * pol(2, 20); near(abs(v_g3), 10.0); near(deg(v_g3), 110.0)
near(1 / (1000 * 40) * 1e6, 25.0)

# --- AC Circuit Analysis & 9.12 Phasor Diagrams (H-1 .. H-8) ---
# H-1: Series RLC: v_s = 100 cos(1000t + 30°) V, R=30 Ω, L=80 mH (j80), C=25 μF (-j40)
# Z = 30 + j40 = 50∠53.13° -> I = 2∠-23.13° A -> i(t) = 2 cos(1000t - 23.13°) A
Z_h1 = 30 + 80j - 40j; I_h1 = pol(100, 30) / Z_h1
near(abs(I_h1), 2.0); near(deg(I_h1), -23.13, rel=2e-3)

# H-2: Parallel admittances: I_s = 10∠0° A into 10 Ω || (3+j4 Ω) || (-j5 Ω)
# Y = 0.1 + (0.12 - j0.16) + j0.20 = 0.22 + j0.04? Make super clean:
# 10 Ω (0.1 S) || (4+j3 -> 0.16-j0.12? No, 3+j4 -> 0.12-j0.16) || (-j2.5 -> +j0.4) -> Y = 0.22+j0.24
# Clean 3-4-5! 10 Ω (0.1 S) || (6+j8 -> 0.06-j0.08 S) || (-j5 -> +j0.2 S) -> Y = 0.16 + j0.12 = 0.2∠36.87° S!
# Z = 5∠-36.87° Ω -> V = 10*(5∠-36.87°) = 50∠-36.87° V; I_R = 5∠-36.87° A!
Y_h2 = 0.1 + 1 / (6 + 8j) + 1 / (-5j); Z_h2 = 1 / Y_h2
near(abs(Z_h2), 5.0); near(deg(Z_h2), -36.87, rel=2e-3)

# H-3: Purely resistive Im Z = 0: Z = jωL + (R || 1/jωC) with R=10 Ω, L=2 mH, C=50 μF.
# Im Z = ωL - ω R^2 C / (1 + ω^2 R^2 C^2) = 0 -> 1 + ω^2 R^2 C^2 = R^2 C / L = 100*50u / 2m = 2.5
# -> ω^2 R^2 C^2 = 1.5 -> ω = sqrt(1.5)/(10*50u) = 2449.5 rad/s.
# Make exact integer! R^2 C / L = 5 -> e.g. R=10, C=100 μF, L=2 mH -> R^2 C / L = 100*100u/2m = 5
# -> ω^2 (1e-3)^2 = 4 -> ω = 2000 rad/s! And at ω=2000, Re Z = R / (1+4) = 10/5 = 2 Ω!
R_h3, L_h3, C_h3 = 10.0, 2e-3, 100e-6
w_h3 = math.sqrt((R_h3 ** 2 * C_h3 - L_h3) / (L_h3 * R_h3 ** 2 * C_h3 ** 2))
Z_h3 = 1j * w_h3 * L_h3 + par(R_h3, 1 / (1j * w_h3 * C_h3))
near(w_h3, 2000.0); near(Z_h3.real, 2.0); near(Z_h3.imag, 0.0)

# H-4: AC supernode (same topology as B-2 with L/C):
# I_s = 5∠0° A into node 1; Z1 = 4 Ω (node 1 to gnd); V_s = 10∠0° V (+ at 1, - at 2); Z2 = -j4 Ω (node 2 to gnd).
# V1 - V2 = 10; KCL: -5 + V1/4 + V2/(-j4) = 0 -> (V2+10) + j V2 = 20 -> (1+j)V2 = 10 -> V2 = 5 - j5 = 7.071∠-45° V, V1 = 15 - j5 V!
V2_h4 = 10 / (1 + 1j); V1_h4 = V2_h4 + 10
near(abs(V2_h4), 7.071, rel=1e-3); near(deg(V2_h4), -45.0)
near(abs(-5 + V1_h4 / 4 + V2_h4 / (-4j)), 0.0)

# H-6: AC Thévenin Case 2 (same topology as D-2 with j6 Ω instead of 6 Ω shunt):
# 12∠0° V -> 6 Ω (I_x right) -> node a; shunt j6 Ω; dep I source 2*I_x UP into a.
# Open: I_x = (12 - Va)/6. KCL: -I_x + Va/(j6) - 2 I_x = 0 -> Va/(j6) = 3(12 - Va)/6 -> Va = j3(12 - Va)
# -> (1 + j3)Va = j36 -> Va = j36/(1+j3) = (108 + j36)/10 = 10.8 + j3.6 = 11.38∠18.43° V!
# Short a-b: Va = 0 -> I_x = 2 A -> I_sc = 3*I_x = 6∠0° A!
# Z_Th = V_oc / I_sc = (10.8 + j3.6)/6 = 1.8 + j0.6 Ω!
Voc_h6 = 36j / (1 + 3j); Isc_h6 = 6 + 0j; Zth_h6 = Voc_h6 / Isc_h6
near(Zth_h6.real, 1.8); near(Zth_h6.imag, 0.6); near(abs(Voc_h6), 11.38, rel=1e-3)

# H-7: Two frequencies + DC superposition:
# Series R=4 Ω, L=2 H, driven by v_s = 8 + 10 cos(2t) V. Find i(t).
# DC (ω=0): L is wire -> i_DC = 8/4 = 2 A.
# AC (ω=2): Z_L = j4 Ω -> Z = 4+j4 = 5.657∠45° -> I = 10/(5.657∠45°) = 1.768∠-45° A.
# Add in TIME: i(t) = 2 + 1.768 cos(2t - 45°) A!
I_h7 = 10 / (4 + 4j); near(abs(I_h7), 1.768, rel=1e-3); near(deg(I_h7), -45.0)

# H-8: 9.12 Phasor diagram: series R=30 Ω, X_L=j40 Ω driven by V_s = 100∠0° V (same as Mock Q5)
I_h8 = 100 / (30 + 40j); near(abs(I_h8 * 30), 60.0); near(abs(I_h8 * 40j), 80.0)

# --- AC Power (J-1 .. J-5) ---
# J-1: Peak phasors with sine: v = 100 cos(ωt + 20°) V, i = 4 sin(ωt + 50°) = 4 cos(ωt - 40°) A
# S = 0.5*(100∠20°)*(4∠-40°)* = 200∠60° = 100 + j173.2 VA (absorbs 100 W and 173.2 VAR, lagging).
S_j1 = 0.5 * pol(100, 20) * pol(4, -40).conjugate()
near(S_j1.real, 100.0); near(S_j1.imag, 173.2, rel=1e-3)

# J-2: RMS load: 8 kW at pf 0.8 lagging, 240 V rms -> S = 8 + j6 kVA, I = (S/240)* = 33.33 - j25 A, Z = 4.608 + j3.456 Ω
S_j2 = 8000 + 6000j; I_j2 = (S_j2 / 240).conjugate(); Z_j2 = 240 / I_j2
near(Z_j2.real, 4.608, rel=1e-3); near(Z_j2.imag, 3.456, rel=1e-3)

# J-4: Two loads + pf correction + line loss:
# 200 V rms (60 Hz), line R = 0.1 Ω. Load 1: 6 kW @ 0.8 leading (6 - j4.5 kVA); Load 2: 10 kVA @ 0.6 lagging (6 + j8 kVA).
# Wait: make cleaner! Load 1: 8 kW @ 0.8 leading (8 - j6 kVA); Load 2: 15 kVA @ 0.8 lagging (12 + j9 kVA).
# Total S = 20 + j3 kVA? Even cleaner: 20 + j10 kVA (same clean numbers as Eren Ex 10.7: 250 V rms, 0.05 Ω line,
# Load 1 = 8 kW @ 0.8 lead -> 8-j6, Load 2 = 20 kVA @ 0.6 lag -> 12+j16 -> S=20+j10 kVA, I=80-j40 A, |I|=89.44 A, loss=400 W;
# C = 10000/(2π*60*250^2) = 424.4 μF -> |I|=80 A, loss=320 W).
S_j4 = (8000 - 6000j) + (12000 + 16000j); I_j4 = (S_j4 / 250).conjugate()
near(abs(I_j4), 89.44, rel=1e-3); near(abs(I_j4) ** 2 * 0.05, 400.0)
near(10000 / (2 * math.pi * 60 * 250 ** 2) * 1e6, 424.4, rel=1e-3)

# J-5: AC Max Power (Peak vs RMS trap): Z_Th = 6 + j8 Ω, |V_Th| = 120 V.
# Z_L = 6 - j8 Ω. If 120 V is RMS: P_max = 120^2/(4*6) = 600 W. If PEAK: P_max = 120^2/(8*6) = 300 W!
near(120 ** 2 / (4 * 6), 600.0); near(120 ** 2 / (8 * 6), 300.0)



# --- Midterm 2 Fall 2026 (MT-1 .. MT-3) ---
# MT-1: before: 90 V, 13+12 then 30||6 (L wire). i_L(0)=2.5 A. After: L sees 6 + 30||(12+8) = 18 Ω, τ = 2 ms.
I_mt1 = 90 / (13 + 12 + par(30, 6)); near(I_mt1, 3.0); near(I_mt1 * par(30, 6) / 6, 2.5)
near(6 + par(30, 12 + 8), 18.0); near(0.036 / 18, 2e-3); near(6 * 2.5, 15.0)
# MT-2: + at bottom -> v_f = -20 V, τ1 = 4 ms; v(2.5 ms) = -9.294; then R_Th = 400 Ω, τ2 = 3.2 ms, v_f = -6 V.
v_mt2 = -20 + 20 * math.exp(-2.5e-3 / 4e-3); near(v_mt2, -9.294, rel=1e-3)
near(par(500, 2000), 400.0); near(400 * 8e-6, 3.2e-3)
vf_mt2 = (0.025 - 20 / 500) / (1 / 500 + 1 / 2000); near(vf_mt2, -6.0); near(v_mt2 - vf_mt2, -3.294, rel=1e-3)
# MT-3: v_C(0)=75 V, i_L(0)=0.1 A; α=100, ω0²=1e5, ωd=300; i_L = 0.1 + e^{-100t} sin 300t
near(100 * 3 / 4, 75.0); near(1 / (2 * 125 * 40e-6), 100.0); near(1 / (0.25 * 40e-6), 1e5)
f_mt3 = lambda t: 0.1 + math.exp(-100 * t) * math.sin(300 * t)
check_ode_2nd(100, math.sqrt(1e5), 0.1, f_mt3)
near(f_mt3(0), 0.1); near((f_mt3(1e-7) - f_mt3(0)) / 1e-7, 300.0, rel=1e-3)
# v_C = v_L = L di_L/dt -> at 0+ must equal 75 V
near(0.25 * 300, 75.0)


# ==============================================================================
# SHEET CONTENT (sheet_content.py)
# ==============================================================================

from sheet_content import SIDE1_COLUMNS, SIDE1_SECTIONS, SIDE2_COLUMNS, SIDE2_SECTIONS  # noqa: E402
from sheet_content import SIDE3_COLUMNS, SIDE4_COLUMNS  # noqa: E402
from sheet_worked_dc import SIDE3_SECTIONS  # noqa: E402  (pages 3-4: worked textbook examples)
from sheet_worked_ac import SIDE4_SECTIONS  # noqa: E402

# 12d (pf 0.95)
near(8000 * (0.75 - math.tan(math.acos(0.95))) / (2 * math.pi * 60 * 240 ** 2) * 1e6, 155.2, rel=1e-3)
# 11b (P9.85) and 12f (P10.44)
I_85 = 440 / 22 + 440 / 22j; near(I_85.real, 20); near(I_85.imag, -20)
Vs_85 = 440 + (0.2 + 1.6j) * I_85; near(abs(Vs_85), 476.8, rel=1e-3); near(deg(Vs_85), 3.37, rel=5e-3)
Vs_85c = 440 + (0.2 + 1.6j) * 20; near(abs(Vs_85c), 445.2, rel=1e-3); near(deg(Vs_85c), 4.12, rel=5e-3)
Zth_44 = par(60e3j, 60e3) - 40e3j; near(Zth_44.real, 30e3); near(Zth_44.imag, -10e3)
Vth_44 = 90 * 60e3 / (60e3 + 60e3j); near(abs(Vth_44) ** 2 / (8 * 30e3) * 1e3, 16.875, rel=1e-3)
# 6a / 7c / 4a: dividers
near(40 * 120 / 240, 20.0)




# ==============================================================================
# VALIDATE EVERY SCHEMATIC & MATH DELIMITER, THEN EMIT TYPESCRIPT
# ==============================================================================

def validate_text(label, text):
    assert not any(ord(c) < 32 and c not in '\n\t' for c in text), f'control char in {label}'
    assert text.replace('\\$', '').count('$') % 2 == 0, f'odd $ in {label}: {text[:120]}'
    n_sch = 0
    for src in re.findall(r'```schematic\n(.*?)```', text, re.S):
        topo = _schematic.topology(src)
        assert not topo['errors'], f'schematic errors in {label}: {topo["errors"]}\n{src}'
        n_sch += 1
    return n_sch


def check_columns():
    for secs, cols in ((SIDE1_SECTIONS, SIDE1_COLUMNS), (SIDE2_SECTIONS, SIDE2_COLUMNS),
                       (SIDE3_SECTIONS, SIDE3_COLUMNS), (SIDE4_SECTIONS, SIDE4_COLUMNS)):
        ids = [x['id'] for x in secs] + [it['tag'] for x in secs for it in x['items'] if it['kind'] == 'ex']
        flat = [c for col in cols for c in col]
        assert sorted(flat) == sorted(ids), f'column layout mismatch: missing {set(ids)-set(flat)}, unknown {set(flat)-set(ids)}'


def main():
    check_columns()
    n_sch = n_ex = 0
    for side in (SIDE1_SECTIONS, SIDE2_SECTIONS, SIDE3_SECTIONS, SIDE4_SECTIONS):
        for sec in side:
            for item in sec['items']:
                if item['kind'] in ('md', 'ex'):
                    n_sch += validate_text(sec['id'], item['md'])
                    n_ex += item['kind'] == 'ex'

    ts = (
        '// AUTO-GENERATED by scripts/notes221/final/build_sheet.py — do not hand-edit.\n'
        'export type SheetRowItem = {\n'
        '  kind: "row";\n'
        '  k: string;\n'
        '  f: string[];\n'
        '  n: string;\n'
        '  refs: string[];\n'
        '  core: boolean;\n'
        '};\n'
        'export type SheetMdItem = {\n'
        '  kind: "md";\n'
        '  md: string;\n'
        '  core: boolean;\n'
        '};\n'
        'export type SheetExItem = {\n'
        '  kind: "ex";\n'
        '  tag: string;\n'
        '  title: string;\n'
        '  md: string;\n'
        '  core: boolean;\n'
        '};\n'
        'export type SheetItem = SheetRowItem | SheetMdItem | SheetExItem;\n'
        'export type SheetSection = {\n'
        '  id: string;\n'
        '  title: string;\n'
        '  core: boolean;\n'
        '  items: SheetItem[];\n'
        '};\n\n'
        '/** Page 1: DC through second-order RLC (§2–§7). */\n'
        f'export const SHEET_SIDE1: SheetSection[] = {json.dumps(SIDE1_SECTIONS, ensure_ascii=False, indent=2)};\n\n'
        '/** Page 2: AC (§8–§12). */\n'
        f'export const SHEET_SIDE2: SheetSection[] = {json.dumps(SIDE2_SECTIONS, ensure_ascii=False, indent=2)};\n'
        f'\nexport const SHEET_COLUMNS1: string[][] = {json.dumps(SIDE1_COLUMNS, ensure_ascii=False)};\n'
        f'export const SHEET_COLUMNS2: string[][] = {json.dumps(SIDE2_COLUMNS, ensure_ascii=False)};\n'
        '\n/** Pages 3-4: worked textbook examples. */\n'
        f'export const SHEET_SIDE3: SheetSection[] = {json.dumps(SIDE3_SECTIONS, ensure_ascii=False, indent=2)};\n\n'
        f'export const SHEET_SIDE4: SheetSection[] = {json.dumps(SIDE4_SECTIONS, ensure_ascii=False, indent=2)};\n'
        f'export const SHEET_COLUMNS3: string[][] = {json.dumps(SIDE3_COLUMNS, ensure_ascii=False)};\n'
        f'export const SHEET_COLUMNS4: string[][] = {json.dumps(SIDE4_COLUMNS, ensure_ascii=False)};\n'
    )
    with open(OUT_TS, 'w', encoding='utf-8') as f:
        f.write(ts)
    print(f'Wrote {OUT_TS}: {len(SIDE1_SECTIONS)} + {len(SIDE2_SECTIONS)} sections, {n_ex} examples, {n_sch} schematics checked.')


if __name__ == '__main__':
    main()
