"""
Dimensionless Numbers Calculator
Chemical Engineering Toolkit

Calculates Prandtl, Schmidt and Nusselt numbers.
"""

def prandtl_number(viscosity, specific_heat, thermal_conductivity):

    if min(viscosity, specific_heat, thermal_conductivity) <= 0:
        raise ValueError("Inputs must be positive.")

    return (viscosity * specific_heat) / thermal_conductivity


def schmidt_number(viscosity, density, diffusivity):

    if min(viscosity, density, diffusivity) <= 0:
        raise ValueError("Inputs must be positive.")

    return viscosity / (density * diffusivity)


def nusselt_number(h, diameter, thermal_conductivity):

    if min(h, diameter, thermal_conductivity) <= 0:
        raise ValueError("Inputs must be positive.")

    return (h * diameter) / thermal_conductivity


# Example calculation
if __name__ == "__main__":

    Pr = prandtl_number(0.001, 4180, 0.6)
    Sc = schmidt_number(0.001, 1000, 1e-9)
    Nu = nusselt_number(500, 0.05, 0.6)

    print("Dimensionless Numbers Calculator")
    print("--------------------------------")
    print("Prandtl Number:", round(Pr, 3))
    print("Schmidt Number:", round(Sc, 3))
    print("Nusselt Number:", round(Nu, 3))
