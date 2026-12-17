#!/usr/bin/env python3
"""
Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy)
Objective: Develop a program to calculate concentration using Beer-Lambert Law.

Formula:
    A = epsilon * c * l
    => c = A / (epsilon * l)

Where:
    A       = Absorbance (dimensionless, >= 0)
    epsilon = Molar absorptivity (L mol^-1 cm^-1, > 0)
    c       = Concentration (mol/L or M)
    l       = Path length (cm, > 0)
"""


def calculate_concentration(
    absorbance: float, molar_absorptivity: float, path_length_cm: float
) -> tuple[float, float]:
    """
    Calculate molar concentration (mol/L) and percent transmittance (%T).

    Returns:
        (concentration_mol_per_l, percent_transmittance)
    """
    if absorbance < 0:
        raise ValueError("Absorbance cannot be negative.")
    if molar_absorptivity <= 0:
        raise ValueError("Molar absorptivity (epsilon) must be greater than zero.")
    if path_length_cm <= 0:
        raise ValueError("Path length (l) must be greater than zero.")

    concentration = absorbance / (molar_absorptivity * path_length_cm)
    percent_transmittance = (10.0 ** (2.0 - absorbance))
    return concentration, percent_transmittance


def get_validated_float(prompt: str, allow_zero: bool = False) -> float:
    """Read a validated float from the user."""
    while True:
        try:
            val = float(input(prompt).strip())
            if allow_zero:
                if val < 0:
                    print("Error: Value cannot be negative.")
                    continue
            else:
                if val <= 0:
                    print("Error: Value must be greater than zero.")
                    continue
            return val
        except ValueError:
            print("Error: Please enter a valid numerical value.")


def main() -> None:
    """Main menu for Assignment 7."""
    while True:
        print("\n" + "=" * 58)
        print("   ASSIGNMENT 7: BEER-LAMBERT LAW CALCULATOR (UV SPEC)")
        print("=" * 58)
        print("1. Calculate Concentration using Beer-Lambert Law (A = εcl)")
        print("2. Exit")
        choice = input("\nSelect an option (1-2): ").strip()

        if choice == "1":
            print("\n--- Enter UV Spectroscopy Measurements ---")
            absorbance = get_validated_float("Enter Absorbance (A): ", allow_zero=True)
            epsilon = get_validated_float("Enter Molar Absorptivity ε (L·mol⁻¹·cm⁻¹): ")
            path_len = get_validated_float("Enter Path Length l (cm): ")

            conc, transmittance = calculate_concentration(absorbance, epsilon, path_len)

            print("\n" + "=" * 58)
            print("             BEER-LAMBERT LAW RESULT")
            print("=" * 58)
            print(f"Absorbance (A)             : {absorbance:.4f}")
            print(f"Molar Absorptivity (ε)     : {epsilon:.4f} L·mol⁻¹·cm⁻¹")
            print(f"Path Length (l)            : {path_len:.4f} cm")
            print("-" * 58)
            print(f"Concentration (c = A/εl)   : {conc:.6e} mol/L ({conc:.6f} M)")
            print(f"Concentration (mmol/L)     : {conc * 1000:.6f} mM")
            print(f"Transmittance (%T)         : {transmittance:.2f}%")
            print("=" * 58)
        elif choice == "2":
            print("Exiting Beer-Lambert Law Calculator.")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
