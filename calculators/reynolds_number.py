"""
Reynolds Number Calculator
Chemical Engineering Toolkit

Calculates Reynolds number and identifies
the flow regime in a pipe.
"""


def reynolds_number(density, velocity, diameter, viscosity):

    if min(density, diameter, viscosity) <= 0:
        raise ValueError("Density, diameter and viscosity must be positive.")

    reynolds = (density * velocity * diameter) / viscosity

    if reynolds < 2300:
        flow = "Laminar Flow"
    elif reynolds <= 4000:
        flow = "Transitional Flow"
    else:
        flow = "Turbulent Flow"

    return reynolds, flow


def main():

    print("\n=== REYNOLDS NUMBER CALCULATOR ===")
    print("Chemical Engineering Toolkit\n")

    try:
        density = float(input("Enter fluid density (kg/m3): "))
        velocity = float(input("Enter fluid velocity (m/s): "))
        diameter = float(input("Enter pipe diameter (m): "))
        viscosity = float(input("Enter dynamic viscosity (Pa.s): "))

        re, flow = reynolds_number(
            density, velocity, diameter, viscosity
        )

        print("\n------ RESULTS ------")
        print(f"Reynolds Number: {re:.2f}")
        print(f"Flow Regime: {flow}")

    except ValueError as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
