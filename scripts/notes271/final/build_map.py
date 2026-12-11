"""Course map for the ELEC 271 final, plus 08/09 retitled as not on the final."""
from flib import *

MAP = "7145f989-9157-4148-b309-71029d0b5768"
U = f"http://127.0.0.1:8000/courses/{C}/docs/"
D = {"01": "a20960cb-7622-43c0-8daf-c706abd4b2e5", "02": "120cfcb1-7126-46ec-9e94-3780eabbd8cd",
     "03": "22833a28-26bd-49d0-abf5-658b3a0fe16b", "04": "eb495e0b-1700-4b5f-8c8c-0bc5ed5654f2",
     "05": "94194019-710f-4708-a832-334dfe2a94ce", "06": "24cd951d-3484-4122-931d-a6e1bf806334",
     "07": "d89deb82-07b2-4f37-8601-a1ef1dca50e3", "08": "11731286-840b-48ab-aec2-532865e6dcc1",
     "09": "a693d4b9-a30c-4e29-b5e1-ee1f0ec71380", "FS": "6482cfd8-3e61-4b98-84c3-32ff34039087"}


def link(k, text):
    return f"[{text}]({U}{D[k]})"


B = [
    h("Final exam: study plan"),
    p("**Scope (prof's announcements):** Sections 1–6 and problem sets 1–5. **No VHDL.** Latches, flip-flops and FSMs (PS6–PS7) are not on it. "
      "Know the 2- and 3-input AND/OR/NOT/XOR/XNOR truth tables by heart (Dec 9)."),
    tbl(["When", "Study", "Time"], [
        ["**Dec 10 (today)**", link("04", "04 · Implementation Technology (rest of Section 3)") + " — gate tables, CMOS ON/OFF table, noise margin, PLA/LUT/FPGA, tri-state", "≈1.5 h"],
        ["**Dec 11**", link("05", "05 · K-maps and minimum-cost logic (Section 4)"), "≈2 h"],
        ["**Dec 11**", link("06", "06 · Numbers and adders (Section 5)"), "≈2 h"],
        ["**Dec 11**", link("07", "07 · Muxes, Shannon, decoders (Section 6)"), "≈2 h"],
    ]),
    p("Each note ends with a **★ checklist**. When all four are done, redo the six Fall 2025 questions with only the formula sheet (≈45 min): they are inside the notes, answers hidden."),
    tbl(["Fall 2025 final question", "Marks", "Where"], [
        ["Q1 K-map minimum POS with don't-cares, PIs and EPIs", "5", "Note 05, Q6"],
        ["Q2 decimal / binary / hex table", "3", "Note 06, Q1"],
        ["Q3 right shifter from 2-to-1 muxes", "4", "Note 07, Q9"],
        ["Q4 Shannon's expansion, 2-to-1 and 4-to-1 mux", "12", "Note 07, Q4"],
        ["Q5 CMOS circuit: function and ON/OFF table", "6", "Note 04, Q5 (drawing rules: note 03)"],
        ["Q6 adder–subtractor: sum, C, V", "8", "Note 06, Q9"],
    ]),
    p("**Optional reference:** " + link("FS", "Final Exam Study Notes (Sections 1–6)") + " — the long all-in-one version. You don't need it if you finish 04–07."),
    p("**Not on the final:** " + link("08", "08") + " and " + link("09", "09") + " (sequential circuits), all VHDL, ROM and SRAM/DRAM slides."),
    h("Midterm (done)"),
    p(link("01", "01 · Binary Numbers") + " · " + link("02", "02 · Logic Circuits") + " · " + link("03", "03 · Implementation Technology, CMOS") +
      ". Sections 1–2 and the CMOS half of Section 3 come back on the final; review them only if time is left (01 for Fall 2025 Q2, 03 for Q5)."),
]

if __name__ == "__main__":
    replace_doc(MAP, "ELEC 271: Course map", B)
    for k, t in (("08", "08 · Not on final · Latches, Flip-Flops, Registers, Counters"), ("09", "09 · Not on final · Finite-State Machines")):
        path = f"courses/{C}/documents/{D[k]}"
        d = api(path)
        if not DRY:
            api(path, {"expected_revision": d["revision"], "title": t, "operations": [], "actor": "agent"}, "PATCH")
        print("retitled", t)
