# 16-bit hybrid adder with a 6T XOR cell

**EPICS 2026 · Team A23 · Siddhartha Academy of Higher Education, Vijayawada**

We built a six-transistor XOR cell in Cadence Virtuoso, integrated it into a one-bit hybrid full adder and connected 16 stages to add two unsigned words and a carry-in. We used Cadence Spectre to study the sum and carry waveforms, power consumption and propagation delay.

[Design procedure](design/README.md) · [Waveform checks](waveforms/README.md) · [Performance calculations](docs/performance.md) · [Run the tests](verification/README.md)

[![Carry connections between 16 one-bit full adders in Cadence Virtuoso](design/carry-chain.png)](design/adder-16bit.png)

The academic project is titled *A High-Throughput, Energy-Efficient 16-Bit Hybrid Parallel-Prefix Adder Architecture*. The report discusses parallel carry computation. The circuit above uses **ripple carry**. Each stage passes its carry to the next, as described on slide 22 of the [project presentation](docs/presentation.pptx). The hybrid logic is in the full-adder cell.

## What the waveforms show

![Cadence transient plot showing Cout followed by S1 through S7 over 100 ns](waveforms/sum-carry.png)

At **7.5 ns**, both operands are `FFFF` and the carry-in is high. The expected 17-bit result is `1FFFF`. The plot shows a high carry-out and all seven visible sum bits high. At **12.5 ns**, both inputs and carry-in are zero, and all eight displayed outputs are low.

| Check | Result | Scope |
| --- | --- | --- |
| [One-bit Cadence capture](waveforms/full-adder.png) | All 8 input combinations matched | Sum and carry at 20 sample times |
| [16-bit Cadence captures](waveforms/README.md) | 20 of 20 samples matched | Four distinct stimuli, `Cout` and `S1`–`S7` visible |
| [Verilog reference model](verification/adder.v) | 10,010 checks passed | All 16 sum bits and carry-out in digital simulation |

The image checks read settled logic levels. The full-width check runs a separate functional model. The published materials contain schematic captures and plots. A transistor-level rerun requires the original cell views or netlist, device models and simulation settings.

## Power and delay

The project reports **1.50 µW** average power and **35 ps** delay. The table compares these figures with the conventional design in Table 4.1 of the report.

| Metric | Conventional | Hybrid | Reduction |
| --- | ---: | ---: | ---: |
| Average power, reported | 2.10 µW | 1.50 µW | 28.57% |
| Delay, reported | 48 ps | 35 ps | 27.08% |
| Power–delay product, calculated | 100.8 aJ | 52.5 aJ | 47.92% |
| Energy–delay product, calculated | 4.8384 × 10⁻²⁷ J·s | 1.8375 × 10⁻²⁷ J·s | 62.02% |

Multiplying µW by ps gives attojoules. The original table labels PDP in fJ, a factor of 1,000 higher. The reported EDP agrees with the calculation. The calculations here use the printed power and delay and assume the energy interval equals the delay. [See the original values, unit conversion and measurement limits](docs/performance.md).

## Project materials

[Report (PDF)](docs/report.pdf) · [Presentation (PPTX)](docs/presentation.pptx) · [Poster (PDF)](docs/poster.pdf) · [6T XOR](design/xor-6t.png) · [One-bit schematic](design/full-adder.jpeg) · [16-bit testbench](design/testbench.png)

**Team A23** — [K. Johith Vikram](https://github.com/johithvikram72-ux), G. Charan and N. Jaswitha<br>
**Project guide** — Dr. Satyajeet Sahoo<br>
Department of Electronics and Communication Engineering, Velagapudi Ramakrishna Siddhartha School of Engineering<br>
Engineering Projects in Community Services (24EC381), December 2026

The public copies omit student roll numbers and workstation details. The archived documents retain the original project terminology and performance table.
