# Circuit design and simulation procedure

[Project overview](../README.md) · [Captured waveforms](../waveforms/README.md) · [Performance](../docs/performance.md)

## 1. Six-transistor XOR

![Cadence schematic showing the six MOS devices and the A, B and XOR pins](xor-6t.png)

The XOR output goes high when the inputs differ. The schematic shows three PMOS and three NMOS devices. The design uses this compact cell to reduce the number of switched devices in the full adder. Its actual power depends on the load, signal swing and switching activity.

To check the cell in Virtuoso, attach the appropriate technology library, reproduce the device connections and supply pins, and run **Check and Save**. Create a symbol and a transient testbench. Drive all four input pairs. In the order `00, 01, 10, 11`, the expected output is `0, 1, 1, 0`.

Inspect both high levels in the [standalone XOR capture](../waveforms/xor.jpeg). They reach different voltages for the two unequal input pairs. Check the receiving gate's input thresholds and the loaded output swing before claiming full-swing operation.

## 2. One-bit hybrid full adder

![One-bit hybrid full adder with sum and carry paths](full-adder.jpeg)

For bit position `i`, the two operands produce a propagate bit `P` and a generate bit `G`. Here `⊕` denotes XOR, `∧` denotes AND and `∨` denotes OR.

| Signal | Logic |
| --- | --- |
| Propagate | `P = A ⊕ B` |
| Generate | `G = A ∧ B` |
| Sum | `S = P ⊕ Cin` |
| Carry | `Cout = G ∨ (P ∧ Cin)` |

If both operand bits are one, the cell generates a carry. If exactly one is high, it passes the input carry through. If both are zero, it clears the carry.

Build the one-bit symbol, exercise every input combination and sample after the transitions settle. Compare both outputs to the table below. The [one-bit plot](../waveforms/full-adder.png) covers all eight combinations.

| A | B | Cin | Sum | Cout |
|:-:|:-:|:---:|:---:|:----:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

## 3. Sixteen-stage integration

[![The sixteen-stage carry connection in the top-level schematic](carry-chain.png)](adder-16bit.png)

Instantiate 16 copies of the one-bit symbol. Drive the first stage with the external carry-in. Connect each carry-out to the next stage's carry-in. Collect the 16 sum outputs and route the last carry to `Cout`. In the reference model, `A1`, `B1` and `S1` correspond to bit 0.

This connection creates a ripple-carry path. A parallel-prefix network combines propagate and generate signals over groups of bits so several carries can be determined in parallel. The project discusses that architecture, but the [top-level schematic](adder-16bit.png) and slide 22 of the [presentation](../docs/presentation.pptx) document a stage-by-stage chain.

## 4. Transient simulation

![Cadence testbench showing input sources and the 16-bit adder symbol](testbench.png)

Connect the operand sources and carry-in as shown. In Spectre, save every input, all 16 sum outputs, carry-out and supply current. Use the [captured stimulus sequence](../waveforms/README.md) for a functional check and the [carry propagation test](../docs/performance.md) for timing. Compare the 17-bit result with `A + B + Cin` at settled sample times.

The diagrams describe the implementation. Exact analog reproduction requires the technology models, transistor netlist or Virtuoso library, sources, loading and analysis settings used in the original run.
