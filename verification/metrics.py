"""Recompute Table 4.1 with the stated power and delay units and Tobs = tp."""
from decimal import Decimal as D


def metrics(power_uw, delay_ps):
    p = D(power_uw) * D("1e-6")
    t = D(delay_ps) * D("1e-12")
    return p, t, p*t, p*t*t


if __name__ == "__main__":
    conventional = metrics("2.10", "48")
    hybrid = metrics("1.50", "35")
    print("Metric       Conventional        Hybrid        Reduction")
    for metric, ref, new in zip(("Power W", "Delay s", "PDP J", "EDP J s"),
                                conventional, hybrid):
        reduction = 100 * (1 - new/ref)
        print(f"{metric:<11} {ref:>13.4E} {new:>14.4E} {reduction:>15.2f}%")
