# Power, propagation delay and energy

[Project overview](../README.md) · [Calculation script](../verification/metrics.py)

## Reported measurements

The [report](report.pdf) gives the following values in Table 4.1 on printed page 26. Slide 23 of the [presentation](presentation.pptx) and the [poster](poster.pdf) repeat the comparison.

| Quantity as printed | Conventional | Proposed |
| --- | ---: | ---: |
| Power | 2.10 µW | 1.50 µW |
| Delay | 48 ps | 35 ps |
| PDP | 100.8 fJ | 52.5 fJ |
| EDP | 4.8384 × 10⁻²⁷ J·s | 1.8375 × 10⁻²⁷ J·s |

The table gives one delay per design. It does not identify a launch pin, a receiving pin, the transition direction or a worst-case path. The 35 ps value therefore describes the reported delay only. It cannot establish the maximum clock rate or the delay through all 16 stages.

## Unit check

Let **P** be the average power, **t** the propagation delay and **T** the interval over which energy is measured. The power–delay product is **P × t**. Energy is **P × T**, and the energy–delay product is **P × T × t**. Following Section 4.9 of the report, the calculation below sets **T = t**. A different integration interval would change the EDP.

| Calculation | Conventional | Hybrid |
| --- | ---: | ---: |
| Power in watts | 2.10 × 10⁻⁶ | 1.50 × 10⁻⁶ |
| Delay in seconds | 48 × 10⁻¹² | 35 × 10⁻¹² |
| PDP in joules | 1.008 × 10⁻¹⁶ | 5.25 × 10⁻¹⁷ |
| PDP in attojoules | 100.8 | 52.5 |
| EDP in joule-seconds | 4.8384 × 10⁻²⁷ | 1.8375 × 10⁻²⁷ |

For the hybrid adder, 1.50 × 10⁻⁶ W multiplied by 35 × 10⁻¹² s gives **52.5 aJ**, or **0.0525 fJ**. Multiplying by 35 × 10⁻¹² s again gives **1.8375 × 10⁻²⁷ J·s**. The printed PDP values are 1,000 times the products of the listed power and delay. Both EDP values agree with the calculation using the listed µW and ps. The discrepancy is confined to the PDP row.

The percentage reduction is `100 × (conventional − hybrid) / conventional`. Correcting the unit on both PDP values leaves their percentage reduction unchanged. Run `python3 verification/metrics.py` from the repository root to reproduce them.

## How to repeat the comparison in Spectre

1. Record the reference circuit, device models, process corner, supply, temperature, input edge rates, output loads and simulation step limits. Use the same conditions and switching sequence for both designs.
2. Integrate the power drawn from all supply rails over the same settled interval and divide by the interval length. Document the current sign convention and whether the input drivers contribute.
3. For a carry-path test, hold `A = AAAA` and `B = 5555` in hexadecimal. Every bit then propagates a carry. Toggle `Cin` in both directions and measure the corresponding transitions at `Cout` and the most significant sum bit. Record the threshold, for example 50% of the supply, and report rising and falling delays separately.
4. Exercise operand-to-sum and operand-to-carry transitions as well. Report the slowest observed path with its vector, then compute PDP and EDP using explicitly stated intervals.

These are instructions for a new measurement. The archived screenshots alone do not establish matched conditions or isolate the contribution of the 6T cell.
