"""Which practice problems the Complete Guide keeps, and in what order (easy -> hard).

Keys are section-heading prefixes. Titles must match the PRAC/WORKED titles exactly.
Sections not in ORDER keep their problems in the order written, minus DROP.

Chosen for the student's weak spots (Dec 15): more RLC, the R the L/C sees, AC analysis
edge cases and AC power from zero; mesh edge cases; simple Thévenin to learn the sheet.
Textbook problems first where there's a choice.
"""
ORDER = {
    '1.2': [  # mesh edge cases (nodal is fine)
        'Two outer current sources (known meshes)',
        'Current source between two windows (supermesh)',
        'Dependent source watching the shared branch',
        'Supermesh + dependent source, equations then solve',
    ],
    '1.3': [  # simple Thévenin to learn the sheet's 3 cases
        'Thévenin and maximum power',
        'Thévenin with a dependent source (V_oc, then I_sc)',
        'Thévenin with only a dependent source (1 A test source)',
        'Delta-to-wye bridge',
    ],
    '1.4': [
        'RL natural response and energy %',
        'RC step both ways (Thévenin first)',
        'Sequential switching (RC)',
    ],
    '2.0': [  # the R the L or C sees: easiest edge cases first
        'Dead resistors: across a source, and in series with a current source',
        r'$R_{Th}$ for the second interval of an RC switch problem',
        'Switch cuts off the source, and the L floats',
        r'The $R$ in $\alpha$ for a parallel RLC',
        r'The $R$ in $\alpha$ for a series RLC (Thévenin first)',
        'Inductor across a bridge',
        'Dependent source: use a 1 A test source',
    ],
    '2.1': [  # RLC: natural (no source) -> step -> derived quantities -> switches
        'Series RLC natural response & the sign rule',
        'Parallel RLC natural response: all three shapes',
        'Series RLC natural response',
        'Series RLC: critical R + sign rule, and reverse from roots',
        'Series RLC step response (underdamped)',
        'Series RLC step (critically damped, source changes value)',
        'Parallel RLC step (overdamped, charged capacitor)',
        'Series RLC step + derived current',
        'Inductor voltage v_o and its peak (plus smaller R)',
        'Parallel RLC with two switches',
    ],
    '2.2': [
        'Phasor transforms & adding sinusoids',
        'Inverse phasors & the quadrant trap',
        'Sum of sinusoids & impedance lag time',
    ],
    '2.3': [
        'Simple series RLC in AC',
        'AC current divider (opposite Z on top)',
        'Parallel AC branches (combining 3 impedances)',
        'Simple 1-node AC nodal analysis (with sin → cos)',
        'AC Thévenin — Case A (independent source only)',
        '"Purely resistive" frequency ω (Im Z = 0)',
        'Two-frequency AC superposition (different ω’s)',
        'AC + DC superposition',
        'AC Thévenin — Case B (dependent source: V_oc, then I_sc)',
    ],
}

DROP = {
    # 1.2-1.4
    'Bridge fed by a current source', 'Floating dependent voltage source (supernode)',
    'Norton equivalent with a dependent source', 'Superposition with a dependent source',
    'Max power with a current-controlled source',
    'RL with a dependent source and a jumping voltage', 'Sequential switching (RL)', 'RC with capacitors in series',
    # 2.0-2.3
    r'Same idea in AC: $Z_{Th}$ seen by a load',
    'Series RLC natural (overdamped, two quantities)',
    'Reading sinusoids, evaluating & triangle RMS', 'Single inductor, single capacitor & finding C from V, I',
    'Phasor diagram: phase-shifting bridge as R_x varies (9.12)',
    'Phasor diagram: line + inductive load + parallel capacitor (9.12)',
    # 2.4 power (kept in written order: it already goes easy -> hard by job)
    'Complex power of a capacitor from its voltage', 'Source power equals line + load (conservation)',
    'New line loss after the capacitor', 'Max power when the Thévenin is given',
    # 3.2 mixed
    'Bridge with 20 V source and 2 A current source', 'RL step response when a switch opens',
    'Reverse RL time constant + AC source transforms + non-sinusoidal RMS',
    'Diamond bridge Δ→Y and source power',
    'RL natural response after a two-position switch', 'RC with two switches (sequential switching)',
}
