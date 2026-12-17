#!/usr/bin/env python3
"""
Assignment 5: Periodic Properties and Electronic Configuration
Unit VII - Periodic Properties
Title: Development of an Electronic Configuration and Periodic Properties Calculator

Features:
1. Accepts atomic number (Z = 1 to 118) from the user.
2. Computes and displays electronic configuration using the Aufbau principle
   (and notes well-known experimental exceptions such as Cr and Cu).
3. Identifies Period and Block (s, p, d, f) of the element.
4. Displays the number of valence electrons.
5. Classifies the element as Representative, Transition, or Inner-Transition.
6. Additional Task: Displays a formatted database of the first 20 elements
   (atomic numbers, symbols, names, electronic configurations, valence electrons).
"""

# Aufbau filling order: (principal quantum number n, subshell, max electrons)
AUFBAU_ORDER = [
    (1, "s", 2),
    (2, "s", 2),
    (2, "p", 6),
    (3, "s", 2),
    (3, "p", 6),
    (4, "s", 2),
    (3, "d", 10),
    (4, "p", 6),
    (5, "s", 2),
    (4, "d", 10),
    (5, "p", 6),
    (6, "s", 2),
    (4, "f", 14),
    (5, "d", 10),
    (6, "p", 6),
    (7, "s", 2),
    (5, "f", 14),
    (6, "d", 10),
    (7, "p", 6),
]

# Well-known experimental exceptions to strict Aufbau filling
EXPERIMENTAL_EXCEPTIONS = {
    24: "[Ar] 3d5 4s1 (half-filled d-subshell stability)",
    29: "[Ar] 3d10 4s1 (completely filled d-subshell stability)",
    41: "[Kr] 4d4 5s1",
    42: "[Kr] 4d5 5s1",
    44: "[Kr] 4d7 5s1",
    45: "[Kr] 4d8 5s1",
    46: "[Kr] 4d10",
    47: "[Kr] 4d10 5s1",
    78: "[Xe] 4f14 5d9 6s1",
    79: "[Xe] 4f14 5d10 6s1",
}

NOBLE_GAS_Z = {2, 10, 18, 36, 54, 86, 118}

# Complete list of element (Symbol, Name) for Z = 1..118
ELEMENTS = [
    ("H", "Hydrogen"), ("He", "Helium"), ("Li", "Lithium"), ("Be", "Beryllium"),
    ("B", "Boron"), ("C", "Carbon"), ("N", "Nitrogen"), ("O", "Oxygen"),
    ("F", "Fluorine"), ("Ne", "Neon"), ("Na", "Sodium"), ("Mg", "Magnesium"),
    ("Al", "Aluminium"), ("Si", "Silicon"), ("P", "Phosphorus"), ("S", "Sulfur"),
    ("Cl", "Chlorine"), ("Ar", "Argon"), ("K", "Potassium"), ("Ca", "Calcium"),
    ("Sc", "Scandium"), ("Ti", "Titanium"), ("V", "Vanadium"), ("Cr", "Chromium"),
    ("Mn", "Manganese"), ("Fe", "Iron"), ("Co", "Cobalt"), ("Ni", "Nickel"),
    ("Cu", "Copper"), ("Zn", "Zinc"), ("Ga", "Gallium"), ("Ge", "Germanium"),
    ("As", "Arsenic"), ("Se", "Selenium"), ("Br", "Bromine"), ("Kr", "Krypton"),
    ("Rb", "Rubidium"), ("Sr", "Strontium"), ("Y", "Yttrium"), ("Zr", "Zirconium"),
    ("Nb", "Niobium"), ("Mo", "Molybdenum"), ("Tc", "Technetium"), ("Ru", "Ruthenium"),
    ("Rh", "Rhodium"), ("Pd", "Palladium"), ("Ag", "Silver"), ("Cd", "Cadmium"),
    ("In", "Indium"), ("Sn", "Tin"), ("Sb", "Antimony"), ("Te", "Tellurium"),
    ("I", "Iodine"), ("Xe", "Xenon"), ("Cs", "Cesium"), ("Ba", "Barium"),
    ("La", "Lanthanum"), ("Ce", "Cerium"), ("Pr", "Praseodymium"), ("Nd", "Neodymium"),
    ("Pm", "Promethium"), ("Sm", "Samarium"), ("Eu", "Europium"), ("Gd", "Gadolinium"),
    ("Tb", "Terbium"), ("Dy", "Dysprosium"), ("Ho", "Holmium"), ("Er", "Erbium"),
    ("Tm", "Thulium"), ("Yb", "Ytterbium"), ("Lu", "Lutetium"), ("Hf", "Hafnium"),
    ("Ta", "Tantalum"), ("W", "Tungsten"), ("Re", "Rhenium"), ("Os", "Osmium"),
    ("Ir", "Iridium"), ("Pt", "Platinum"), ("Au", "Gold"), ("Hg", "Mercury"),
    ("Tl", "Thallium"), ("Pb", "Lead"), ("Bi", "Bismuth"), ("Po", "Polonium"),
    ("At", "Astatine"), ("Rn", "Radon"), ("Fr", "Francium"), ("Ra", "Radium"),
    ("Ac", "Actinium"), ("Th", "Thorium"), ("Pa", "Protactinium"), ("U", "Uranium"),
    ("Np", "Neptunium"), ("Pu", "Plutonium"), ("Am", "Americium"), ("Cm", "Curium"),
    ("Bk", "Berkelium"), ("Cf", "Californium"), ("Es", "Einsteinium"), ("Fm", "Fermium"),
    ("Md", "Mendelevium"), ("No", "Nobelium"), ("Lr", "Lawrencium"), ("Rf", "Rutherfordium"),
    ("Db", "Dubnium"), ("Sg", "Seaborgium"), ("Bh", "Bohrium"), ("Hs", "Hassium"),
    ("Mt", "Meitnerium"), ("Ds", "Darmstadtium"), ("Rg", "Roentgenium"), ("Cn", "Copernicium"),
    ("Nh", "Nihonium"), ("Fl", "Flerovium"), ("Mc", "Moscovium"), ("Lv", "Livermorium"),
    ("Ts", "Tennessine"), ("Og", "Oganesson"),
]


def get_aufbau_subshells(atomic_number: int) -> list[tuple[int, str, int]]:
    """Return list of (n, subshell, electron_count) filled by Aufbau principle."""
    if not (1 <= atomic_number <= 118):
        raise ValueError("Atomic number must be an integer between 1 and 118.")

    remaining = atomic_number
    filled: list[tuple[int, str, int]] = []
    for n, subshell, capacity in AUFBAU_ORDER:
        if remaining <= 0:
            break
        electrons = min(remaining, capacity)
        filled.append((n, subshell, electrons))
        remaining -= electrons
    return filled


def analyze_element(atomic_number: int) -> dict:
    """Compute electronic configuration and periodic properties for atomic number Z."""
    filled = get_aufbau_subshells(atomic_number)
    symbol, name = ELEMENTS[atomic_number - 1]
    config_str = " ".join(f"{n}{sub}^{cnt}" for n, sub, cnt in filled)

    period = max(n for n, _, _ in filled)
    block = filled[-1][1]

    # Calculate valence electrons
    outermost_shell_electrons = sum(cnt for n, _, cnt in filled if n == period)
    if block in ("s", "p"):
        valence_electrons = outermost_shell_electrons
    elif block == "d":
        d_electrons = sum(cnt for n, sub, cnt in filled if n == period - 1 and sub == "d")
        valence_electrons = outermost_shell_electrons if d_electrons == 10 else outermost_shell_electrons + d_electrons
    else:  # f-block
        f_electrons = sum(cnt for n, sub, cnt in filled if n == period - 2 and sub == "f")
        valence_electrons = outermost_shell_electrons + f_electrons

    # Element classification
    if block in ("s", "p"):
        if atomic_number in NOBLE_GAS_Z:
            classification = "Representative Element (Noble Gas, Group 18)"
        else:
            classification = "Representative Element (Main-Group Element)"
    elif block == "d":
        classification = "Transition Element (d-block)"
    else:
        series = "Lanthanide" if period == 6 else "Actinide"
        classification = f"Inner-Transition Element ({series}, f-block)"

    return {
        "atomic_number": atomic_number,
        "symbol": symbol,
        "name": name,
        "configuration": config_str,
        "period": period,
        "block": f"{block}-block",
        "valence_electrons": valence_electrons,
        "outermost_electrons": outermost_shell_electrons,
        "classification": classification,
        "exception_note": EXPERIMENTAL_EXCEPTIONS.get(atomic_number),
    }


def run_element_calculator() -> None:
    """Prompt for an atomic number and display its periodic properties."""
    while True:
        raw = input("\nEnter atomic number Z (1 - 118): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= 118:
            z = int(raw)
            break
        print("Error: Please enter a whole number between 1 and 118.")

    info = analyze_element(z)

    print("\n" + "=" * 68)
    print(f"  ELEMENT: {info['name']} ({info['symbol']})  |  Atomic Number (Z) = {info['atomic_number']}")
    print("=" * 68)
    print(f"Electronic Configuration : {info['configuration']}")
    if info["exception_note"]:
        print(f"Experimental Exception   : {info['exception_note']}")
    print(f"Period                   : {info['period']}")
    print(f"Block                    : {info['block']}")
    print(f"Valence Electrons        : {info['valence_electrons']}")
    print(f"Classification           : {info['classification']}")
    print("=" * 68)


def display_first_20_elements() -> None:
    """Additional Task: Display database of the first 20 elements."""
    print("\n" + "=" * 82)
    print("               DATABASE OF THE FIRST 20 ELEMENTS (Z = 1 to 20)")
    print("=" * 82)
    print(
        f"{'Z':>3} | {'Symbol':<6} | {'Element':<12} | "
        f"{'Electronic Configuration (Aufbau)':<38} | {'Valence e-'}"
    )
    print("-" * 82)
    for z in range(1, 21):
        info = analyze_element(z)
        print(
            f"{info['atomic_number']:>3} | {info['symbol']:<6} | {info['name']:<12} | "
            f"{info['configuration']:<38} | {info['valence_electrons']:>5}"
        )
    print("=" * 82)


def main() -> None:
    """Main menu for Assignment 5."""
    while True:
        print("\n" + "=" * 64)
        print("  ASSIGNMENT 5: PERIODIC PROPERTIES & ELECTRONIC CONFIGURATION")
        print("=" * 64)
        print("1. Calculate Electronic Configuration & Periodic Properties (Z = 1-118)")
        print("2. Display Database of the First 20 Elements")
        print("3. Exit")
        choice = input("\nSelect an option (1-3): ").strip()

        if choice == "1":
            run_element_calculator()
        elif choice == "2":
            display_first_20_elements()
        elif choice == "3":
            print("Exiting Electronic Configuration Calculator.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
