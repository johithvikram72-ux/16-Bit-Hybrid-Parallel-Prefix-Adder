# Reading the Cadence captures

[Project overview](../README.md) · [Circuit design](../design/README.md) · [Reproduce these checks](../verification/README.md)

## One-bit test

![One-bit transient plot showing SUM, Cout, Cin, B1 and A1](full-adder.png)

Each sample is taken at the center of a 5 ns interval. At 2.5 ns the inputs are `A = 1`, `B = 0` and `Cin = 1`, giving `Sum = 0` and `Cout = 1`. At 7.5 ns the carry-in is low, giving `Sum = 1` and `Cout = 0`. Across the 100 ns plot, the 20 midpoint samples cover all eight combinations and agree with the full-adder truth table.

## 16-bit test

![Cadence output capture with carry-out and the first seven sum outputs](sum-carry.png)

The input plots show a pattern that repeats every 20 ns. The table uses the first cycle. Read `A1` and `B1` as the least significant bits. Read `S7…S1` from the bottom sum trace upward. Hexadecimal operands and results use four digits. The calculated final carry appears separately.

| Sample | A | B | Cin | Expected sum | Expected Cout | Visible S7…S1 | Visible Cout |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2.5 ns | `5555` | `5555` | 1 | `AAAB` | 0 | `0101011` | 0 |
| 7.5 ns | `FFFF` | `FFFF` | 1 | `FFFF` | 1 | `1111111` | 1 |
| 12.5 ns | `0000` | `0000` | 0 | `0000` | 0 | `0000000` | 0 |
| 17.5 ns | `AAAA` | `AAAA` | 0 | `5554` | 1 | `1010100` | 1 |

All 20 samples agree on the eight displayed outputs. The screenshot leaves `S8` through `S16` outside the visible area. The expected upper bits in this table come from arithmetic. For these four patterns the operands are identical, so no bit propagates an incoming carry. A dedicated carry-chain stimulus is important for assessing delay.

## Source plots

| Capture | Signals | Origin |
| --- | --- | --- |
| [XOR](xor.jpeg) | A, B, XOR | Report, Figure 4.2 |
| [Full adder](full-adder.png) | SUM, Cout, Cin, B1, A1 | Slide 13 |
| [Input panel 1](a01-a07.png) | A1–A7 | Slide 16 |
| [Input panel 2](a08-a14.png) | A8–A14 | Slide 17 |
| [Input panel 3](a15-b06.png) | A15–A16, B1–B6 | Slide 18 |
| [Input panel 4](b07-b14.png) | B7–B14 | Slide 19 |
| [Input panel 5](b10-cin.png) | B10–B16, Cin | Slide 20 |
| [Output panel](sum-carry.png) | Cout, S1–S7 | Slide 21 |

The first two input images omit the time axis. The checker aligns them with the other panels using their common horizontal scale and transitions. The overlap on B10–B14 provides a cross-check. The PNGs retain the original plot pixels. Cropping removes the application title bar and desktop details.
