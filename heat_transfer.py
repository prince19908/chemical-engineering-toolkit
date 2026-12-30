"""
Heat Transfer Calculator
Chemical Engineering Toolkit

Calculates heat transfer rate using Fourier's law
of heat conduction.
"""

def heat_transfer(k, area, delta_T, thickness):

    # Check input values
    if k <= 0 or area <= 0 or thickness <= 0:
        raise ValueError("Inputs must be positive.")

    # Fourier's Law of Heat Conduction
    Q = (k * area * delta_T) / thickness

    return Q


# Example calculation
if __name__ == "__main__":

    k = 0.6          # Thermal conductivity (W/m K)
    area = 10        # Area (m²)
    delta_T = 50     # Temperature difference (K)
    thickness = 0.2  # Wall thickness (m)

    Q = heat_transfer(k, area, delta_T, thickness)

    print("Heat Transfer Calculator")
    print("------------------------")
    print("Thermal Conductivity:", k, "W/m K")
    print("Area:", area, "m²")
    print("Temperature Difference:", delta_T, "K")
    print("Thickness:", thickness, "m")
    print("Heat Transfer Rate:", round(Q, 2), "W")
