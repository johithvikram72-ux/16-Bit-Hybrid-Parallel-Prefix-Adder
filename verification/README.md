# Reproduce the checks

Run each command from the [repository root](../README.md). The three checks are independent. None requires Cadence.

## Check the captured signals

Use Python 3 with Pillow installed.

```sh
python3 -m pip install Pillow
python3 verification/check_captures.py
```

The [reader](check_captures.py) checks colored pixels in calibrated high and low bands at 2.5, 7.5, …, 97.5 ns. It rejects ambiguous levels and disagreement between duplicate input traces. It compares one-bit SUM and Cout to the truth table and the visible multi-bit outputs to the corresponding bits of `A + B + Cin`. Its calibration applies only to the included, unscaled PNGs. This is a logic-level reading of the screenshots. It cannot measure analog noise margins, glitches or propagation delay.

Expected results are 20 matching one-bit samples covering all eight combinations, and 20 matching samples of the visible 16-bit outputs covering four distinct stimuli. [Inspect the traces and read the sample table](../waveforms/README.md).

## Simulate the digital reference

Use Icarus Verilog with SystemVerilog support. The commands below were tested with Icarus Verilog 12.0.

```sh
iverilog -g2012 -Wall -s tb_adder -o adder.vvp verification/adder.v verification/tb_adder.sv
vvp adder.vvp
```

The [reference](adder.v) instantiates 16 one-bit cells. The [testbench](tb_adder.sv) compares the combined carry and sum with a zero-extended, 17-bit addition. It runs all eight one-bit cases, ten directed 16-bit checks and 10,000 deterministic pseudorandom checks. The first failure stops the run.

```text
PASS all 8 one-bit cases
PASS 10010 16-bit checks including carry-out
```

The directed cases include the four vectors in Table 3.3 of the [report](../docs/report.pdf), with Cin assumed low, the other three inputs in the waveform table and a carry that crosses all 16 stages. The one-unit delay in the testbench only lets digital events settle. The model represents the logic of the cascaded design and does not model the MOS devices.

## Recalculate performance

```sh
python3 verification/metrics.py
```

The [calculation](metrics.py) uses Python's decimal arithmetic and the printed power and delay values. The [unit check](../docs/performance.md) explains the PDP discrepancy and the assumption behind EDP.
