#!/usr/bin/env python3
"""
Assignment 8: IR Functional Group Identification
Objective: Create a simple menu-driven program to identify functional groups
           from IR absorption frequency (wavenumber in cm^-1).

Extension: Uses structured lists of dictionaries for multiple wavenumber ranges.
"""

# Structured dictionary list of IR absorption ranges (in cm^-1).
# Includes all sample ranges (1700 -> C=O, 3200-3600 -> O-H, 2850-3000 -> C-H)
# plus standard engineering chemistry IR bands.
IR_FUNCTIONAL_GROUPS = [
    {
        "min": 3200.0,
        "max": 3600.0,
        "group": "O-H",
        "bond_type": "Hydroxyl stretching (Alcohols / Phenols)",
        "intensity": "Strong, broad",
    },
    {
        "min": 3300.0,
        "max": 3500.0,
        "group": "N-H",
        "bond_type": "Amine / Amide stretching",
        "intensity": "Medium",
    },
    {
        "min": 3260.0,
        "max": 3330.0,
        "group": "≡C-H",
        "bond_type": "Alkyne C-H stretching",
        "intensity": "Strong, sharp",
    },
    {
        "min": 3000.0,
        "max": 3100.0,
        "group": "=C-H",
        "bond_type": "Alkene / Aromatic C-H stretching",
        "intensity": "Medium",
    },
    {
        "min": 2850.0,
        "max": 3000.0,
        "group": "C-H",
        "bond_type": "Alkane C-H stretching",
        "intensity": "Strong",
    },
    {
        "min": 2500.0,
        "max": 3200.0,
        "group": "O-H (Carboxylic Acid)",
        "bond_type": "Carboxylic acid O-H stretching",
        "intensity": "Strong, very broad",
    },
    {
        "min": 2210.0,
        "max": 2260.0,
        "group": "C≡N",
        "bond_type": "Nitrile stretching",
        "intensity": "Medium, sharp",
    },
    {
        "min": 2100.0,
        "max": 2260.0,
        "group": "C≡C",
        "bond_type": "Alkyne stretching",
        "intensity": "Weak to medium",
    },
    {
        "min": 1680.0,
        "max": 1760.0,
        "group": "C=O",
        "bond_type": "Carbonyl stretching (Aldehyde / Ketone / Ester / Acid; ~1700 cm⁻¹)",
        "intensity": "Very strong, sharp",
    },
    {
        "min": 1620.0,
        "max": 1680.0,
        "group": "C=C",
        "bond_type": "Alkene stretching",
        "intensity": "Variable",
    },
    {
        "min": 1450.0,
        "max": 1600.0,
        "group": "C=C (Aromatic)",
        "bond_type": "Aromatic ring stretching",
        "intensity": "Medium to weak",
    },
    {
        "min": 1050.0,
        "max": 1300.0,
        "group": "C-O",
        "bond_type": "Alcohol / Ether / Ester / Acid stretching",
        "intensity": "Strong",
    },
    {
        "min": 500.0,
        "max": 850.0,
        "group": "C-X (Halide)",
        "bond_type": "Carbon-Halogen stretching (C-Cl, C-Br, C-I)",
        "intensity": "Strong",
    },
]


def identify_functional_groups(wavenumber: float) -> list[dict]:
    """Return all probable functional groups whose IR range includes wavenumber."""
    if wavenumber <= 0:
        raise ValueError("Wavenumber must be a positive number (in cm^-1).")
    return [
        entry
        for entry in IR_FUNCTIONAL_GROUPS
        if entry["min"] <= wavenumber <= entry["max"]
    ]


def run_single_peak_lookup() -> None:
    """Identify functional group(s) for a single IR peak wavenumber."""
    while True:
        try:
            wn = float(input("\nEnter IR absorption peak wavenumber (cm⁻¹): ").strip())
            if wn <= 0:
                print("Error: Wavenumber must be positive.")
                continue
            break
        except ValueError:
            print("Error: Please enter a valid numeric wavenumber.")

    matches = identify_functional_groups(wn)
    print("\n" + "=" * 68)
    print(f"  IR PEAK ANALYSIS FOR {wn:.1f} cm⁻¹")
    print("=" * 68)
    if not matches:
        print("No standard functional group matched this exact wavenumber.")
        if wn < 1500:
            print("Note: Values below 1500 cm⁻¹ lie in the Fingerprint Region.")
    else:
        for idx, m in enumerate(matches, start=1):
            print(f"{idx}. Functional Group : {m['group']}")
            print(f"   Bond / Class     : {m['bond_type']}")
            print(f"   Standard Range   : {m['min']:.0f} - {m['max']:.0f} cm⁻¹ ({m['intensity']})")
    print("=" * 68)


def run_multiple_peaks_lookup() -> None:
    """Extension: Identify functional groups for multiple comma-separated IR peaks."""
    raw = input("\nEnter IR peak wavenumbers separated by commas (e.g., 1700, 2920, 3400): ").strip()
    if not raw:
        print("No values entered.")
        return

    parts = [p.strip() for p in raw.split(",") if p.strip()]
    print("\n" + "=" * 72)
    print("                  MULTI-PEAK IR SPECTRUM ANALYSIS")
    print("=" * 72)
    for part in parts:
        try:
            wn = float(part)
            if wn <= 0:
                print(f"  {part:>8} -> Invalid (must be positive)")
                continue
            matches = identify_functional_groups(wn)
            if matches:
                groups = ", ".join(f"{m['group']} ({m['bond_type']})" for m in matches)
                print(f"  {wn:>7.1f} cm⁻¹ -> {groups}")
            else:
                print(f"  {wn:>7.1f} cm⁻¹ -> No standard match / Fingerprint region")
        except ValueError:
            print(f"  {part:>8} -> Invalid numeric value")
    print("=" * 72)


def display_reference_table() -> None:
    """Display all stored IR absorption wavenumber ranges."""
    print("\n" + "=" * 80)
    print("                 IR ABSORPTION FUNCTIONAL GROUP REFERENCE TABLE")
    print("=" * 80)
    print(f"{'Range (cm⁻¹)':<16} | {'Group':<22} | {'Bond Type / Description'}")
    print("-" * 80)
    for entry in IR_FUNCTIONAL_GROUPS:
        rng = f"{entry['min']:.0f} - {entry['max']:.0f}"
        print(f"{rng:<16} | {entry['group']:<22} | {entry['bond_type']}")
    print("=" * 80)


def main() -> None:
    """Main menu for Assignment 8."""
    while True:
        print("\n" + "=" * 60)
        print("   ASSIGNMENT 8: IR FUNCTIONAL GROUP IDENTIFICATION")
        print("=" * 60)
        print("1. Identify Functional Group from a Single IR Peak")
        print("2. Identify Functional Groups from Multiple IR Peaks")
        print("3. View Full IR Absorption Reference Table")
        print("4. Exit")
        choice = input("\nSelect an option (1-4): ").strip()

        if choice == "1":
            run_single_peak_lookup()
        elif choice == "2":
            run_multiple_peaks_lookup()
        elif choice == "3":
            display_reference_table()
        elif choice == "4":
            print("Exiting IR Functional Group Identification Program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
