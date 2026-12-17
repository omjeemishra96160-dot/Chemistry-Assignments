#!/usr/bin/env python3
"""
BT-101 Engineering Chemistry - Programming Assignments (1 to 8)
Unified Launcher Menu
"""

import assignment_01_water_hardness as a1
import assignment_02_lime_soda_softening as a2
import assignment_03_lubricant_properties as a3
import assignment_04_polymer_identification as a4
import assignment_05_electronic_configuration as a5
import assignment_06_wavelength_frequency as a6
import assignment_07_beer_lambert_law as a7
import assignment_08_ir_functional_groups as a8

ASSIGNMENTS = {
    "1": ("Water Analysis and Hardness Calculation", a1.main),
    "2": ("Boiler Water Treatment and Softening (Lime-Soda)", a2.main),
    "3": ("Lubricants and Their Properties (VI, Flash/Fire, Cloud/Pour)", a3.main),
    "4": ("Polymer Classification and Identification", a4.main),
    "5": ("Periodic Properties and Electronic Configuration", a5.main),
    "6": ("Wavelength to Frequency & Wavenumber Conversion (IR)", a6.main),
    "7": ("Beer-Lambert Law Calculator (UV Spectroscopy)", a7.main),
    "8": ("IR Functional Group Identification", a8.main),
}


def main() -> None:
    """Display main launcher menu to run any of Assignments 1-8."""
    while True:
        print("\n" + "=" * 68)
        print("     BT-101 ENGINEERING CHEMISTRY - PROGRAMMING ASSIGNMENTS")
        print("=" * 68)
        for key, (title, _) in ASSIGNMENTS.items():
            print(f"  {key}. Assignment {key}: {title}")
        print("  0. Exit")
        print("=" * 68)

        choice = input("\nSelect an assignment to run (0-8): ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        elif choice in ASSIGNMENTS:
            ASSIGNMENTS[choice][1]()
        else:
            print("Invalid choice. Please enter a number between 0 and 8.")


if __name__ == "__main__":
    main()
