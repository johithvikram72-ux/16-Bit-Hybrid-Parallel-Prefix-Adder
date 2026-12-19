"""Read the logic levels visible in the A23 Cadence plots. Requires Pillow.

The calibration is specific to these PNGs. This reads two bands per trace,
not analog voltages, edge delays or sum bits hidden below the scroll area.
"""
from pathlib import Path
from PIL import Image

WAVES = Path(__file__).resolve().parents[1] / "waveforms"
TIMES = [2.5 + 5 * i for i in range(20)]  # ns, center of each stimulus interval


def levels(name, high_low, x0=330, width=1520):
    """Return a row of bits per time. Coordinates are in native plot pixels."""
    with Image.open(WAVES / (name + ".png")) as original:
        pixels = original.convert("RGB")
    def read(x, high, low):
        def has_line(center):
            # A colored stroke must cross at least 3 of the 5 columns.
            count = 0
            for col in range(x - 2, x + 3):
                for y in range(center - 6, center + 7):
                    rgb = pixels.getpixel((col, y))
                    if max(rgb) > 80 and max(rgb) - min(rgb) > 15:
                        count += 1
                        break
            return count >= 3
        upper, lower = has_line(high), has_line(low)
        if upper == lower:
            raise ValueError(f"{name} ambiguous at x={x}, bands {high}, {low}")
        return int(upper)
    return [[read(round(x0 + width * t / 100), h, l) for h, l in high_low]
            for t in TIMES]


def check_cell():
    # Top to bottom in the one-bit waveform.
    samples = levels("full-adder", [(108, 166), (225, 309), (351, 446),
                                    (480, 576), (609, 705)], 289, 1580)
    seen = set()
    for t, (s, cout, cin, b, a) in zip(TIMES, samples):
        if 2 * cout + s != a + b + cin:
            raise ValueError(f"One-bit mismatch at {t} ns, inputs {(a,b,cin)}")
        seen.add((a, b, cin))
    print(f"One-bit capture: {len(samples)} samples match, {len(seen)}/8 input combinations.")


def word(bits):
    # Interpret pin 1 as the least significant bit.
    return sum(bit << position for position, bit in enumerate(bits))


def check_chain():
    # For each input panel, calibrate the top trace and the row pitch.
    def panel(name, first_high, count):
        highs = [round(first_high + i * 77.45) for i in range(count)]
        return levels(name, [(h, h + 51) for h in highs])

    panels = [panel("a01-a07", 129, 7), panel("a08-a14", 153, 7),
              panel("a15-b06", 109, 8), panel("b07-b14", 118, 8),
              panel("b10-cin", 115, 8)]
    outputs = levels("sum-carry", [(118, 169), (195, 246), (281, 321),
                                   (351, 399), (436, 476), (506, 554),
                                   (591, 631), (661, 709)])
    seen = set()
    print(" t/ns     A     B  Cin   expected   visible Cout S7..S1")
    for t, p1, p2, p3, p4, p5, out in zip(TIMES, *panels, outputs):
        if p4[3:] != p5[:5]:
            raise ValueError(f"B10 through B14 disagree at {t} ns")
        a = word(p1 + p2 + p3[:2])
        b = word(p3[2:] + p4 + p5[5:7])
        cin = p5[-1]
        result = a + b + cin
        cout, low = out[0], word(out[1:])
        print(f"{t:5.1f}  {a:04X}  {b:04X}    {cin}      {result:05X}            {cout}  {low:07b}")
        if (cout, low) != (result >> 16, result & 0x7f):
            raise ValueError(f"Visible output mismatch at {t} ns")
        seen.add((a, b, cin))
    print(f"16-bit capture: {len(outputs)} samples match on Cout and S1-S7, {len(seen)} distinct inputs.")


if __name__ == "__main__":
    check_cell()
    check_chain()
