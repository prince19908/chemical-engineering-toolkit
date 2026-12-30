"""
Darcy Friction Factor Calculator
Chemical Engineering Toolkit

Calculates friction factor using Reynolds number,
pipe diameter and pipe surface roughness.
"""

import math


def friction_factor(Re, diameter, roughness):

    # Check input values
    if Re <= 0 or diameter <= 0 or roughness < 0:
        raise ValueError("Invalid input values.")

    if roughness >= diameter:
        raise ValueError("Roughness must be smaller than diameter.")

    # Laminar flow
    if Re < 2300:
        f = 64 / Re
        regime = "Laminar Flow"

    # Transitional flow
    elif Re < 4000:
        f = 64 / Re
        regime = "Transitional Flow (approximate)"

    # Turbulent flow
    else:
        relative_roughness = roughness / diameter

        f = 0.25 / (
            math.log10(
                relative_roughness / 3.7
                + 5.74 / (Re ** 0.9)
            )
        ) ** 2

        regime = "Turbulent Flow"

    return f, regime


# Example calculation
if __name__ == "__main__":

    Re = 50000
    diameter = 0.05
    roughness = 0.000045

    f, regime = friction_factor(Re, diameter, roughness)

    print("Darcy Friction Factor Calculator")
    print("--------------------------------")
    print("Reynolds Number:", Re)
    print("Friction Factor:", round(f, 5))
    print("Flow Regime:", regime)
