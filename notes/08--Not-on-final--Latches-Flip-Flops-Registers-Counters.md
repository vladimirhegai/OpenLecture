# 08 · Not on final · Latches, Flip-Flops, Registers, Counters

**Not on the final exam.** The Nov 26 announcement says only problem sets 1 to 5 are included, and the Fall 2025 final has no sequential-circuit questions. Keep this note for reference, but spend your time on notes 04 to 07 and the Final Study Notes.

This note develops the storage and timing tasks in Problem Set 6. The referenced textbook figure distinguishes a latch and two edge-triggered flip-flops; the supplied figure pages are available beside these notes.

## Topic 1: Store a bit at a level or an edge

A combinational output depends on current inputs. A **sequential** circuit also depends on stored state. Write $Q$ for the present stored bit and $Q^+$ for its next value.

- **D latch:** transparent while enable is active; it holds its last value while enable is inactive.
- **D flip-flop:** samples D only at its active clock edge; it holds between edges.
- A clock triangle means edge triggering. A bubble at a control input indicates active-low polarity.

A NOR-based **SR latch** holds for S=R=0, sets for S=1,R=0, and resets for S=0,R=1. S=R=1 is forbidden for normal use: both outputs become 0, and release may not establish a predictable state. A NAND SR latch uses active-low controls and different input cases.

```digital
{"kind":"timing","title":"D latch versus rising-edge DFF","unit":"equal intervals; ideal propagation","signals":[{"name":"CLK / EN","wave":"00110011"},{"name":"D","wave":"00010110"},{"name":"Latch Q","wave":"00011110"},{"name":"DFF Q","wave":"00000011"}],"edges":[2,6]}
```

*Both Q values start at 0. D is stable around each rising edge. The latch follows changes during high intervals; the DFF does not.*

**Example: Read the waveform without guessing**

Why does the latch change in interval 3 while the DFF waits until interval 6?

1. CLK is already high in interval 3, so the latch remains transparent.
2. The DFF sampled D=0 at the rising boundary 2 and retains that stored bit.
3. At rising boundary 6, D=1, so the DFF stores 1.

**Answer:** A level-sensitive latch can change several times during one enable window; an edge-triggered DFF updates only at its sampling edge.

| Storage element | Characteristic equation | Input behavior |
|---|---|---|
| D flip-flop | $Q^+=D$ | Copy D at the edge |
| T flip-flop | $Q^+=Q\oplus T$ | T=0 hold; T=1 toggle |
| JK flip-flop | $Q^+=J\overline Q+\overline KQ$ | 00 hold; 01 reset; 10 set; 11 toggle |

| Q → Q+ | D required | T required | J required | K required |
|---|---|---|---|---|
| 0 → 0 | 0 | 0 | 0 | X |
| 0 → 1 | 1 | 1 | 1 | X |
| 1 → 0 | 0 | 1 | X | 1 |
| 1 → 1 | 1 | 0 | X | 0 |

The **excitation table** works backward from a desired state transition to the required flip-flop inputs. X means either binary choice works for that transition; it does not mean a physical unknown should be driven into the pin.

**Example: PS6 Q2: make a JK flip-flop using a T flip-flop**

Find T as a function of J,K,Q.

1. A T flip-flop toggles exactly when the desired next state differs from Q.

   $$T=Q\oplus Q^+$$
2. When Q=0, the desired next state is J, so T=J. When Q=1, the desired next state is NOT K, so T=K.

   $$T=J\overline Q+KQ$$

**Answer:** $T=J\overline Q+KQ$.

**Example: PS6 Q3: asynchronous reset in VHDL**

Describe a T flip-flop whose active-high reset forces Q=0 immediately.

1. Include reset in the sensitivity list and test it before the clock edge.
2. Only the non-reset branch requires a rising clock edge.

**Answer:** Reset does not wait for the clock. Deassertion still has physical recovery/removal constraints.

```vhdl
library ieee;
use ieee.std_logic_1164.all;
entity t_ff is
  port (clk, reset, t : in std_logic; q : out std_logic);
end entity;
architecture rtl of t_ff is
  signal state : std_logic;
begin
  process(clk, reset)
  begin
    if reset='1' then state <= '0';
    elsif rising_edge(clk) then state <= state xor t;
    end if;
  end process;
  q <= state;
end architecture;
```

**Problem: Try it: synchronous clear** (intermediate)

How would the code change if reset must clear the T flip-flop only on a rising edge?

<details><summary>Solution</summary>

1. Use a process sensitive to clk. Test rising_edge(clk) first; inside that branch, test reset before toggling.

**Answer:** Make reset a synchronous decision inside the rising-edge branch. Merely removing reset from the sensitivity list does not change asynchronous-reset logic correctly.

</details>

## Topic 2: Registers and counters

A **register** stores a vector of bits with a shared clock. A parallel load stores all input bits on one edge. A shift register moves stored bits to neighboring positions at each enabled edge; all flip-flops sample their old inputs together.

**Example: PS6 Q4: universal four-bit shift register**

Let Q3Q2Q1Q0 be the stored word. Define mode 00=hold, 01=shift right, 10=shift left, 11=parallel load P3P2P1P0. Fill shifts with 0.

1. Each D input is selected by the same mode bits.
2. For D3, the four choices are Q3, 0, Q2, P3.
3. For D2, the choices are Q2, Q3, Q1, P2.
4. For D1, the choices are Q1, Q2, Q0, P1; for D0: Q0, Q1, 0, P0.

**Answer:** Use one 4-to-1 mux before each DFF. Bit 3 is leftmost/MSB here, so “right” means movement toward bit 0.

For mode bits $M_1M_0$, define selectors $h=\overline M_1\overline M_0$, $r=\overline M_1M_0$, $l=M_1\overline M_0$, and $p=M_1M_0$. For example:

$$D_2=hQ_2+rQ_3+lQ_1+pP_2$$

**Example: PS6 Q7–8: synchronous up/down counter**

Design a three-bit counter. Direction d=0 counts up; d=1 counts down. All flip-flops share one clock.

1. The LSB toggles on every count.

   $$T_0=1$$
2. Bit 1 toggles when Q0=1 going up, or Q0=0 going down.

   $$T_1=Q_0\oplus d$$
3. Bit 2 toggles when both lower bits are 1 going up, or both are 0 going down.

   $$T_2=(Q_1\oplus d)(Q_0\oplus d)$$
4. Convert to D inputs by XORing the present bit with its toggle command.

   $$D_i=Q_i\oplus T_i$$

**Answer:** T equations implement PS6 Q7; the D equations implement Q8. The direction input must satisfy timing at the sampling edge.

**Example: PS6 Q6: divide a clock**

How can T flip-flops generate 50 MHz and 25 MHz from a 100 MHz clock?

1. A TFF with T=1 toggles on every active edge. Its output needs two input periods to complete one period.
2. Use that 50-MHz output to clock another toggling stage to obtain 25 MHz.

**Answer:** Each stage divides frequency by two. This ripple arrangement has cumulative clock-to-Q delays; a synchronous counter is another design with a different timing structure.

```digital
{"kind":"timing","title":"Ripple frequency division","unit":"1 ns per interval; 1 ns delay per FF","signals":[{"name":"100 MHz","wave":"0000011111000001111100000111110000011111"},{"name":"50 MHz","wave":"0000001111111111000000000011111111110000"},{"name":"25 MHz","wave":"0000000111111111111111111110000000000000"}]}
```

*Positive-edge TFFs, initially zero. Q1 rises 1 ns after the input edge; Q2 rises another 1 ns later. Illustrative delays, not measured device values.*

**Problem: Try it: trace one edge** (intermediate)

A right-shifting four-bit register stores 1011 and uses zero fill. What are its values after the next two active edges?

<details><summary>Solution</summary>

1. Every flip-flop reads the old neighboring bit at the edge.

   $$1011\to0101\to0010$$

**Answer:** 0101, then 0010. Do not repeatedly overwrite bits within a single clock edge.

</details>

## Topic 3: Setup, hold, and maximum clock frequency

A flip-flop needs input D stable during a small interval around its active clock edge.

- **Setup time** $t_{setup}$: stable before the edge.
- **Hold time** $t_{hold}$: stable after the edge.
- **Clock-to-Q** $t_{cq}$: delay from the edge until its output changes.

Violations can lead to an incorrect capture or metastability; the exact resolved output is not determined by an ideal timing diagram.

For a register → combinational logic → register path with the same clock, zero clock skew, and no added timing uncertainty:

$$T_{clk}\ge t_{cq,\max}+t_{comb,\max}+t_{setup}$$

$$t_{cq,\min}+t_{comb,\min}\ge t_{hold}$$

Use the **longest** data path for setup and the **shortest** for hold. Clock skew and uncertainty alter these bounds; the equations above explicitly omit them.

**Example: Find the clock limit and check hold**

Let $t_{cq,max}=2$ ns, $t_{comb,max}=7.5$ ns, $t_{setup}=1$ ns. The corresponding minimum delays are 0.6 ns and 0.4 ns; hold is 0.8 ns. Assume zero skew.

1. Add the maximum delays and setup time.

   $$T_{min}=2+7.5+1=10.5\ \mathrm{ns}$$
2. Invert the minimum period.

   $$f_{max}=\tfrac1{10.5\ \mathrm{ns}}\approx95.24\ \mathrm{MHz}$$
3. Check the minimum path separately.

   $$0.6+0.4=1.0\ \mathrm{ns}\ge0.8\ \mathrm{ns}$$

**Answer:** Setup limits the clock to about 95.24 MHz; hold passes with 0.2 ns slack. These illustrative values are not a solution to PS6 Q11’s unsupplied textbook timing data.

**Problem: Try it: does slowing the clock fix hold?** (intermediate)

A path has tcq,min=0.2 ns, tcomb,min=0.1 ns, and thold=0.5 ns. Can increasing the clock period fix the violation under the same zero-skew assumptions?

<details><summary>Solution</summary>

1. The earliest new data arrives in 0.3 ns, which is 0.2 ns too early.
2. The same-edge hold inequality contains no clock-period term.

**Answer:** No. The minimum path or clock timing must change; a slower clock alone does not repair this hold violation.

</details>
