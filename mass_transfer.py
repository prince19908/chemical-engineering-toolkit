"""
Mass Transfer Calculator
Chemical Engineering Toolkit

Calculates mass transfer rate using Fick's First Law.
"""

def mass_transfer(D, area, delta_C, thickness):

    # Check input values
    if D <= 0 or area <= 0 or thickness <= 0:
        raise ValueError("Inputs must be positive.")

    # Fick's First Law
    J = D * delta_C / thickness

    # Mass transfer rate
    rate = J * area

    return J, rate


# Example calculation
if __name__ == "__main__":

    D = 2e-5           # Diffusivity (m²/s)
    area = 5           # Area (m²)
    delta_C = 10       # Concentration difference (mol/m³)
    thickness = 0.01   # Film thickness (m)

    J, rate = mass_transfer(D, area, delta_C, thickness)

    print("Mass Transfer Calculator")
    print("------------------------")
    print("Diffusivity:", D, "m²/s")
    print("Area:", area, "m²")
    print("Concentration Difference:", delta_C, "mol/m³")
    print("Film Thickness:", thickness, "m")
    print("Molar Flux:", J, "mol/m²/s")
    print("Mass Transfer Rate:", rate, "mol/s")
