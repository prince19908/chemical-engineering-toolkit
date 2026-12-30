"""
Pressure Drop Calculator
Chemical Engineering Toolkit

Calculates pressure drop in a pipe using
the Darcy-Weisbach equation.
"""


def pressure_drop(f, length, diameter, density, velocity):

    if min(f, length, diameter, density, velocity) <= 0:
        raise ValueError("All inputs must be positive.")

    # Darcy-Weisbach equation
    delta_p = (
        f * (length / diameter)
        * (density * velocity**2 / 2)
    )

    return delta_p


# Example calculation
if __name__ == "__main__":

    f = 0.025
    length = 100
    diameter = 0.05
    density = 1000
    velocity = 2

    dp = pressure_drop(f, length, diameter, density, velocity)

    print("Pressure Drop Calculator")
    print("------------------------")
    print("Friction Factor:", f)
    print("Pressure Drop:", round(dp, 2), "Pa")
    print("Pressure Drop:", round(dp / 1000, 3), "kPa")
