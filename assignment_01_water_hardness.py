#!/usr/bin/env python3
"""
Assignment 1: Water Analysis and Hardness Calculation
Unit I - Water Chemistry
Title: Development of a Water Quality Analysis Program

Features:
1. Calculates total hardness of a water sample in ppm (mg/L) as CaCO3
   using EDTA titration data: Hardness = (V * M * 100000) / S
2. Classifies water hardness category based on the calculated value.
3. Additional Task: Calculates percentage contribution of temporary
   and permanent hardness when both values are provided.
"""


def get_positive_float(prompt: str, allow_zero: bool = False) -> float:
    """Prompt the user until a valid non-negative (or strictly positive) float is entered."""
    while True:
        try:
            value = float(input(prompt).strip())
            if allow_zero:
                if value < 0:
                    print("Error: Value cannot be negative. Please try again.")
                    continue
            else:
                if value <= 0:
                    print("Error: Value must be greater than zero. Please try again.")
                    continue
            return value
        except ValueError:
            print("Error: Please enter a valid numerical value.")


def calculate_total_hardness(
    edta_volume_ml: float, edta_molarity: float, sample_volume_ml: float
) -> float:
    """
    Calculate total hardness in mg/L (ppm) as CaCO3.

    Formula:
        Hardness = (V * M * 100000) / S
    Where:
        V = Volume of EDTA consumed (mL)
        M = Molarity of EDTA (mol/L)
        S = Volume of water sample (mL)
    """
    if sample_volume_ml <= 0:
        raise ValueError("Volume of water sample must be greater than zero.")
    if edta_volume_ml < 0 or edta_molarity < 0:
        raise ValueError("EDTA volume and molarity must be non-negative.")
    return (edta_volume_ml * edta_molarity * 100000.0) / sample_volume_ml


def classify_water_hardness(hardness_ppm: float) -> str:
    """Return the standard water hardness category based on ppm (mg/L) as CaCO3."""
    if hardness_ppm <= 60.0:
        return "Soft Water (0 - 60 mg/L)"
    elif hardness_ppm <= 120.0:
        return "Moderately Hard Water (61 - 120 mg/L)"
    elif hardness_ppm <= 180.0:
        return "Hard Water (121 - 180 mg/L)"
    else:
        return "Very Hard Water (> 180 mg/L)"


def calculate_hardness_percentages(
    temporary_hardness: float, permanent_hardness: float
) -> tuple[float, float, float]:
    """
    Calculate total hardness and percentage contributions of temporary
    and permanent hardness.

    Returns:
        (total_hardness, temp_percentage, perm_percentage)
    """
    if temporary_hardness < 0 or permanent_hardness < 0:
        raise ValueError("Hardness values cannot be negative.")
    total = temporary_hardness + permanent_hardness
    if total == 0:
        return 0.0, 0.0, 0.0
    temp_pct = (temporary_hardness / total) * 100.0
    perm_pct = (permanent_hardness / total) * 100.0
    return total, temp_pct, perm_pct


def run_edta_hardness_calculator() -> None:
    """Interactive workflow for EDTA titration hardness calculation."""
    print("\n--- Total Hardness Calculation (EDTA Titration) ---")
    sample_vol = get_positive_float("Enter volume of water sample S (mL): ")
    edta_vol = get_positive_float("Enter volume of EDTA consumed V (mL): ", allow_zero=True)
    edta_molarity = get_positive_float("Enter molarity of EDTA M (mol/L): ")

    hardness = calculate_total_hardness(edta_vol, edta_molarity, sample_vol)
    category = classify_water_hardness(hardness)

    print("\n" + "=" * 52)
    print("              WATER HARDNESS RESULT")
    print("=" * 52)
    print(f"Sample Volume (S)      : {sample_vol:.2f} mL")
    print(f"EDTA Consumed (V)      : {edta_vol:.2f} mL")
    print(f"EDTA Molarity (M)      : {edta_molarity:.4f} M")
    print(f"Total Hardness         : {hardness:.2f} mg/L (ppm) as CaCO3")
    print(f"Hardness Category      : {category}")
    print("=" * 52)


def run_percentage_contribution() -> None:
    """Interactive workflow for temporary vs. permanent hardness percentage."""
    print("\n--- Temporary & Permanent Hardness Percentage ---")
    temp_h = get_positive_float(
        "Enter Temporary Hardness (mg/L or ppm as CaCO3): ", allow_zero=True
    )
    perm_h = get_positive_float(
        "Enter Permanent Hardness (mg/L or ppm as CaCO3): ", allow_zero=True
    )

    total, temp_pct, perm_pct = calculate_hardness_percentages(temp_h, perm_h)

    print("\n" + "=" * 52)
    print("       HARDNESS PERCENTAGE CONTRIBUTION")
    print("=" * 52)
    if total == 0:
        print("Total Hardness         : 0.00 mg/L (Pure / Zero Hardness Water)")
    else:
        print(f"Temporary Hardness     : {temp_h:.2f} mg/L ({temp_pct:.2f}%)")
        print(f"Permanent Hardness     : {perm_h:.2f} mg/L ({perm_pct:.2f}%)")
        print(f"Total Hardness         : {total:.2f} mg/L (100.00%)")
        print(f"Hardness Category      : {classify_water_hardness(total)}")
    print("=" * 52)


def main() -> None:
    """Main menu for Assignment 1."""
    while True:
        print("\n" + "=" * 56)
        print("  ASSIGNMENT 1: WATER QUALITY ANALYSIS & HARDNESS")
        print("=" * 56)
        print("1. Calculate Total Hardness using EDTA Titration")
        print("2. Calculate % Contribution of Temporary & Permanent Hardness")
        print("3. Exit")
        choice = input("\nSelect an option (1-3): ").strip()

        if choice == "1":
            run_edta_hardness_calculator()
        elif choice == "2":
            run_percentage_contribution()
        elif choice == "3":
            print("Exiting Water Quality Analysis Program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
