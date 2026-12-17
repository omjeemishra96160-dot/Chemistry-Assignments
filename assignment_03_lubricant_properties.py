#!/usr/bin/env python3
"""
Assignment 3: Lubricants and Their Properties
Unit III - Lubricants and Lubrication
Title: Development of a Lubricant Property Calculator

Features:
1. Accepts kinematic viscosity at 40°C (U) and 100°C (Y) in cSt.
2. Calculates Viscosity Ratio (v40 / v100).
3. Calculates Viscosity Index (VI) using the standard ASTM D2270 method
   (tabulated reference L and H values for 2 <= Y <= 70 cSt, and ASTM equations
   for Y > 70 cSt, supporting both VI <= 100 and VI > 100).
4. Accepts Flash Point and Fire Point and checks whether Fire Point > Flash Point.
5. Accepts Cloud Point and Pour Point and displays them.
6. Additional Task: Compares two lubricants based on their Viscosity Index
   and identifies which lubricant has the higher VI.
"""

import math

# Standard ASTM D2270 reference table: (Y in cSt at 100°C, L, H)
ASTM_D2270_TABLE = [
    (2.0, 7.994, 6.394),
    (2.5, 11.40, 8.880),
    (3.0, 14.97, 11.46),
    (3.5, 19.03, 14.34),
    (4.0, 23.72, 17.56),
    (4.5, 29.13, 21.15),
    (5.0, 35.17, 25.00),
    (5.5, 41.80, 29.09),
    (6.0, 48.94, 33.43),
    (6.5, 56.60, 37.98),
    (7.0, 64.77, 42.73),
    (7.5, 73.44, 47.66),
    (8.0, 82.61, 52.78),
    (8.5, 92.27, 58.08),
    (9.0, 102.4, 63.56),
    (9.5, 113.1, 69.21),
    (10.0, 124.2, 75.04),
    (11.0, 147.9, 87.20),
    (12.0, 173.4, 100.0),
    (13.0, 200.8, 113.4),
    (14.0, 229.9, 127.4),
    (15.0, 260.8, 142.0),
    (16.0, 293.5, 157.2),
    (17.0, 328.0, 173.0),
    (18.0, 364.3, 189.4),
    (19.0, 402.4, 206.4),
    (20.0, 442.3, 223.9),
    (22.0, 527.5, 260.7),
    (24.0, 619.9, 299.6),
    (26.0, 719.4, 340.6),
    (28.0, 826.0, 383.7),
    (30.0, 939.7, 428.8),
    (35.0, 1255.0, 550.2),
    (40.0, 1615.0, 683.9),
    (45.0, 2020.0, 829.8),
    (50.0, 2469.0, 987.9),
    (55.0, 2962.0, 1158.0),
    (60.0, 3500.0, 1340.0),
    (65.0, 4082.0, 1534.0),
    (70.0, 4708.0, 1740.0),
]


def get_float(prompt: str, min_value: float | None = None) -> float:
    """Prompt until a valid floating-point number (respecting optional min_value) is entered."""
    while True:
        try:
            val = float(input(prompt).strip())
            if min_value is not None and val < min_value:
                print(f"Error: Value must be at least {min_value}.")
                continue
            return val
        except ValueError:
            print("Error: Please enter a valid numerical value.")


def get_l_and_h(v100: float) -> tuple[float, float]:
    """
    Determine ASTM D2270 reference values L and H for kinematic viscosity
    at 100°C (v100 in cSt).
    """
    if v100 < 2.0:
        raise ValueError("Kinematic viscosity at 100°C must be at least 2.0 cSt for ASTM D2270.")

    if v100 > 70.0:
        # Standard ASTM D2270 equations for Y > 70 cSt
        L = 0.8353 * (v100 ** 2) + 14.67 * v100 - 216.0
        H = 0.1684 * (v100 ** 2) + 11.85 * v100 - 97.0
        return L, H

    # Linear interpolation on ASTM D2270 table for 2.0 <= Y <= 70.0
    for i in range(len(ASTM_D2270_TABLE) - 1):
        y1, l1, h1 = ASTM_D2270_TABLE[i]
        y2, l2, h2 = ASTM_D2270_TABLE[i + 1]
        if y1 <= v100 <= y2:
            if y2 == y1:
                return l1, h1
            ratio = (v100 - y1) / (y2 - y1)
            L = l1 + ratio * (l2 - l1)
            H = h1 + ratio * (h2 - h1)
            return L, H

    return ASTM_D2270_TABLE[-1][1], ASTM_D2270_TABLE[-1][2]


def calculate_viscosity_ratio(v40: float, v100: float) -> float:
    """Calculate viscosity ratio = v40 / v100."""
    if v40 <= 0 or v100 <= 0:
        raise ValueError("Viscosities must be greater than zero.")
    return v40 / v100


def calculate_viscosity_index(v40: float, v100: float) -> float:
    """
    Calculate Viscosity Index (VI) using ASTM D2270.
    - Procedure A (U >= H): VI = ((L - U) / (L - H)) * 100
    - Procedure B (U < H):  N = (log10(H) - log10(U)) / log10(Y)
                            VI = ((10^N - 1) / 0.00715) + 100
    """
    if v40 <= 0 or v100 < 2.0:
        raise ValueError("v40 must be > 0 cSt and v100 must be >= 2.0 cSt.")

    L, H = get_l_and_h(v100)
    U = v40

    if U >= H:
        return ((L - U) / (L - H)) * 100.0
    else:
        n_exp = (math.log10(H) - math.log10(U)) / math.log10(v100)
        return ((10.0 ** n_exp) - 1.0) / 0.00715 + 100.0


def run_property_calculator() -> None:
    """Interactive calculator for lubricant properties."""
    print("\n--- Lubricant Property Calculator ---")
    v40 = get_float("Enter kinematic viscosity at 40°C (cSt): ", min_value=0.01)
    v100 = get_float("Enter kinematic viscosity at 100°C (cSt, >= 2.0): ", min_value=2.0)

    visc_ratio = calculate_viscosity_ratio(v40, v100)
    vi = calculate_viscosity_index(v40, v100)

    flash_pt = get_float("Enter Flash Point (°C): ")
    fire_pt = get_float("Enter Fire Point (°C): ")
    cloud_pt = get_float("Enter Cloud Point (°C): ")
    pour_pt = get_float("Enter Pour Point (°C): ")

    fire_higher = fire_pt > flash_pt

    print("\n" + "=" * 58)
    print("             LUBRICANT PROPERTIES SUMMARY")
    print("=" * 58)
    print(f"Kinematic Viscosity @ 40°C  : {v40:.2f} cSt")
    print(f"Kinematic Viscosity @ 100°C : {v100:.2f} cSt")
    print(f"Viscosity Ratio (v40/v100)  : {visc_ratio:.3f}")
    print(f"Viscosity Index (ASTM D2270): {vi:.2f}")
    print("-" * 58)
    print(f"Flash Point                 : {flash_pt:.2f} °C")
    print(f"Fire Point                  : {fire_pt:.2f} °C")
    if fire_higher:
        print(
            f"Flash/Fire Check            : VALID (Fire Point is higher by "
            f"{fire_pt - flash_pt:.2f} °C)"
        )
    else:
        print("Flash/Fire Check            : WARNING (Fire Point is NOT higher than Flash Point!)")
    print("-" * 58)
    print(f"Cloud Point                 : {cloud_pt:.2f} °C")
    print(f"Pour Point                  : {pour_pt:.2f} °C")
    if cloud_pt < pour_pt:
        print("Note                        : Cloud Point is typically >= Pour Point.")
    print("=" * 58)


def compare_two_lubricants() -> None:
    """Additional Task: Compare two lubricants based on their Viscosity Index."""
    print("\n--- Compare Two Lubricants by Viscosity Index ---")
    name1 = input("Enter name of Lubricant 1 (default: Lubricant A): ").strip() or "Lubricant A"
    v40_1 = get_float(f"  {name1} viscosity at 40°C (cSt): ", min_value=0.01)
    v100_1 = get_float(f"  {name1} viscosity at 100°C (cSt, >= 2.0): ", min_value=2.0)

    name2 = input("Enter name of Lubricant 2 (default: Lubricant B): ").strip() or "Lubricant B"
    v40_2 = get_float(f"  {name2} viscosity at 40°C (cSt): ", min_value=0.01)
    v100_2 = get_float(f"  {name2} viscosity at 100°C (cSt, >= 2.0): ", min_value=2.0)

    vi1 = calculate_viscosity_index(v40_1, v100_1)
    vi2 = calculate_viscosity_index(v40_2, v100_2)

    print("\n" + "=" * 58)
    print("             VISCOSITY INDEX COMPARISON")
    print("=" * 58)
    print(f"{name1:<25} : VI = {vi1:.2f} (Ratio = {v40_1 / v100_1:.3f})")
    print(f"{name2:<25} : VI = {vi2:.2f} (Ratio = {v40_2 / v100_2:.3f})")
    print("-" * 58)
    if vi1 > vi2:
        print(
            f"Result: {name1} has a HIGHER Viscosity Index by {vi1 - vi2:.2f} points.\n"
            f"        It maintains more stable viscosity across temperature changes."
        )
    elif vi2 > vi1:
        print(
            f"Result: {name2} has a HIGHER Viscosity Index by {vi2 - vi1:.2f} points.\n"
            f"        It maintains more stable viscosity across temperature changes."
        )
    else:
        print("Result: Both lubricants have the SAME Viscosity Index.")
    print("=" * 58)


def main() -> None:
    """Main menu for Assignment 3."""
    while True:
        print("\n" + "=" * 58)
        print("   ASSIGNMENT 3: LUBRICANTS AND THEIR PROPERTIES")
        print("=" * 58)
        print("1. Calculate Lubricant Properties (VI, Ratio, Flash/Fire, Cloud/Pour)")
        print("2. Compare Two Lubricants Based on Viscosity Index")
        print("3. Exit")
        choice = input("\nSelect an option (1-3): ").strip()

        if choice == "1":
            run_property_calculator()
        elif choice == "2":
            compare_two_lubricants()
        elif choice == "3":
            print("Exiting Lubricant Property Calculator.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
