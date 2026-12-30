"""
Heat Exchanger Calculator
Chemical Engineering Toolkit

Calculates Log Mean Temperature Difference (LMTD)
and heat transfer rate.
"""

import math


def heat_exchanger(U, area, delta_T1, delta_T2):

    if min(U, area, delta_T1, delta_T2) <= 0:
        raise ValueError("Inputs must be positive.")

    # Calculate LMTD
    if delta_T1 == delta_T2:
        LMTD = delta_T1
    else:
        LMTD = (delta_T1 - delta_T2) / math.log(delta_T1 / delta_T2)

    # Heat transfer rate
    Q = U * area * LMTD

    return LMTD, Q


# Example calculation
if __name__ == "__main__":

    U = 500
    area = 20
    delta_T1 = 80
    delta_T2 = 40

    LMTD, Q = heat_exchanger(U, area, delta_T1, delta_T2)

    print("Heat Exchanger Calculator")
    print("-------------------------")
    print("Overall Heat Transfer Coefficient:", U, "W/m² K")
    print("Heat Transfer Area:", area, "m²")
    print("LMTD:", round(LMTD, 2), "K")
    print("Heat Transfer Rate:", round(Q, 2), "W")
