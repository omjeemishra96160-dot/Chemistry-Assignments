#!/usr/bin/env python3
"""
Assignment 4: Polymer Classification and Identification
Unit IV - Polymer and Polymerization
Title: Development of a Polymer Identification System

Features:
1. Menu-driven system to classify commonly used engineering polymers.
2. Identifies Thermoplastic vs. Thermosetting classification.
3. Displays monomer(s), important properties, and engineering applications.
4. Covers all 10 required polymers: PVC, PMMA, Teflon, Nylon-6, Nylon-6,6,
   Polyester, Phenol-formaldehyde resin, Urea-formaldehyde resin, Buna-N, Buna-S.
5. Additional Task: Identifies biodegradable polymers separately.
"""

POLYMERS = [
    {
        "name": "PVC",
        "full_name": "Polyvinyl Chloride (PVC)",
        "aliases": ["pvc", "polyvinyl chloride", "poly(vinyl chloride)"],
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Vinyl chloride (CH2=CH-Cl)",
        "properties": [
            "Rigid, tough, and flame-retardant",
            "Resistant to water, acids, alkalis, and weathering",
            "Good electrical insulator; softens on heating",
        ],
        "applications": [
            "Water supply and drainage pipes, fittings",
            "Electrical cable insulation and conduits",
            "Window frames, flooring sheets, and raincoats",
        ],
    },
    {
        "name": "PMMA",
        "full_name": "Polymethyl Methacrylate (PMMA / Plexiglass)",
        "aliases": ["pmma", "polymethyl methacrylate", "plexiglass", "perspex", "lucite"],
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Methyl methacrylate [CH2=C(CH3)-COOCH3]",
        "properties": [
            "High optical clarity and transparency (lightweight glass substitute)",
            "Good impact strength and UV/weather resistance",
            "Easily molded and machined",
        ],
        "applications": [
            "Aircraft canopies, automobile tail-light lenses, and safety glazing",
            "Optical lenses, contact lenses, and display boards",
            "Dentures and biomedical implants",
        ],
    },
    {
        "name": "Teflon",
        "full_name": "Polytetrafluoroethylene (Teflon / PTFE)",
        "aliases": ["teflon", "ptfe", "polytetrafluoroethylene"],
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Tetrafluoroethylene (CF2=CF2)",
        "properties": [
            "Extremely low coefficient of friction (non-stick surface)",
            "High thermal stability (up to ~260°C) and chemical inertness",
            "Excellent electrical insulation and zero moisture absorption",
        ],
        "applications": [
            "Non-stick coatings for cookware and industrial rollers",
            "Chemical-resistant gaskets, seals, valves, and pump linings",
            "High-frequency electrical insulation and low-friction bearings",
        ],
    },
    {
        "name": "Nylon-6",
        "full_name": "Nylon-6 (Polycaprolactam)",
        "aliases": ["nylon-6", "nylon 6", "nylon6", "polycaprolactam"],
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Caprolactam (epsilon-caprolactam)",
        "properties": [
            "High tensile strength, elasticity, and abrasion resistance",
            "Good fatigue resistance and self-lubricating nature",
            "Resistant to oils, greases, and most organic solvents",
        ],
        "applications": [
            "Tyre cords, ropes, fishing nets, and industrial fabrics",
            "Gears, bearings, bushes, and engineering moldings",
            "Carpets and hosiery fibers",
        ],
    },
    {
        "name": "Nylon-6,6",
        "full_name": "Nylon-6,6 (Polyhexamethylene adipamide)",
        "aliases": ["nylon-6,6", "nylon 6,6", "nylon 66", "nylon-66", "nylon66"],
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Hexamethylenediamine [H2N-(CH2)6-NH2] + Adipic acid [HOOC-(CH2)4-COOH]",
        "properties": [
            "Very high mechanical strength, toughness, and melting point (~265°C)",
            "Excellent wear resistance and stiffness",
            "Good resistance to hydrocarbons and chemicals",
        ],
        "applications": [
            "Automotive engine components, radiator end-tanks, and gears",
            "Bristles for brushes, parachute fabrics, and tyre cords",
            "Electrical connectors and cable ties",
        ],
    },
    {
        "name": "Polyester",
        "full_name": "Polyester (PET / Terylene / Dacron)",
        "aliases": ["polyester", "pet", "terylene", "dacron", "polyethylene terephthalate"],
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Ethylene glycol + Terephthalic acid (or Dimethyl terephthalate)",
        "properties": [
            "High tensile strength, crease resistance, and dimensional stability",
            "Low moisture absorption and good chemical resistance",
            "Excellent barrier properties against gases",
        ],
        "applications": [
            "Textile fibers, wrinkle-free garments, and safety belts",
            "Beverage bottles, food packaging films, and magnetic recording tapes",
            "Electrical insulation films and reinforced composites",
        ],
    },
    {
        "name": "Phenol-formaldehyde resin",
        "full_name": "Phenol-Formaldehyde Resin (Bakelite)",
        "aliases": ["phenol-formaldehyde resin", "phenol formaldehyde resin", "phenol-formaldehyde", "bakelite"],
        "type": "Thermosetting",
        "biodegradable": False,
        "monomers": "Phenol (C6H5OH) + Formaldehyde (HCHO)",
        "properties": [
            "Hard, rigid, scratch-resistant, and infusible cross-linked structure",
            "High heat resistance and flame retardancy",
            "Excellent electrical insulation and resistance to acids/solvents",
        ],
        "applications": [
            "Electrical switches, plugs, sockets, and distributor caps",
            "Handles for pressure cookers, frying pans, and irons",
            "Laminates, adhesives for plywood, and brake linings",
        ],
    },
    {
        "name": "Urea-formaldehyde resin",
        "full_name": "Urea-Formaldehyde Resin",
        "aliases": ["urea-formaldehyde resin", "urea formaldehyde resin", "urea-formaldehyde", "uf resin"],
        "type": "Thermosetting",
        "biodegradable": False,
        "monomers": "Urea [CO(NH2)2] + Formaldehyde (HCHO)",
        "properties": [
            "Hard, rigid, light-colored, and easily pigmentable",
            "Good tensile strength, surface hardness, and electrical insulation",
            "Resistant to oils, greases, and weak organic solvents",
        ],
        "applications": [
            "Adhesives for plywood, particle board, and laminated furniture",
            "Electrical fittings, buttons, bottle caps, and unbreakable tableware",
            "Crease-resistant textile finishes",
        ],
    },
    {
        "name": "Buna-N",
        "full_name": "Buna-N (Nitrile Rubber / NBR)",
        "aliases": ["buna-n", "buna n", "nitrile rubber", "nbr"],
        "type": "Elastomer (Thermosetting after vulcanization)",
        "biodegradable": False,
        "monomers": "1,3-Butadiene + Acrylonitrile",
        "properties": [
            "Outstanding resistance to petroleum oils, fuels, and organic solvents",
            "High tensile strength and abrasion resistance",
            "Good thermal stability compared to natural rubber",
        ],
        "applications": [
            "Fuel hoses, oil seals, O-rings, and gaskets",
            "Conveyor belts, tank linings, and printing rollers",
            "Chemical-resistant protective gloves",
        ],
    },
    {
        "name": "Buna-S",
        "full_name": "Buna-S (Styrene-Butadiene Rubber / SBR)",
        "aliases": ["buna-s", "buna s", "sbr", "styrene-butadiene rubber", "gr-s"],
        "type": "Elastomer (Thermosetting after vulcanization)",
        "biodegradable": False,
        "monomers": "1,3-Butadiene + Styrene",
        "properties": [
            "High abrasion resistance and load-bearing capacity",
            "Good aging stability and toughness when reinforced with carbon black",
            "Poor resistance to oils and non-polar solvents",
        ],
        "applications": [
            "Automobile tyres and floor tiles",
            "Shoe soles, cable insulation, and footwear components",
            "Adhesives, gaskets, and carpet backing",
        ],
    },
    # Biodegradable Polymers (Additional Task)
    {
        "name": "PHBV",
        "full_name": "Poly(3-hydroxybutyrate-co-3-hydroxyvalerate) (PHBV)",
        "aliases": ["phbv", "polyhydroxybutyrate-co-valerate"],
        "type": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "3-Hydroxybutanoic acid + 3-Hydroxypentanoic acid",
        "properties": [
            "Completely biodegradable by soil and marine microorganisms",
            "Biocompatible, non-toxic, and flexible",
            "Moisture-resistant with good barrier properties",
        ],
        "applications": [
            "Controlled drug-release capsules and orthopedic devices",
            "Biodegradable packaging films and disposable containers",
            "Agricultural mulch films",
        ],
    },
    {
        "name": "PLA",
        "full_name": "Polylactic Acid (PLA)",
        "aliases": ["pla", "polylactic acid", "polylactide"],
        "type": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "Lactic acid (2-hydroxypropanoic acid)",
        "properties": [
            "Derived from renewable plant starch (corn/sugarcane)",
            "Biodegradable and compostable under industrial conditions",
            "Good mechanical strength and easy 3D printability",
        ],
        "applications": [
            "Biodegradable food packaging, cups, and cutlery",
            "Surgical sutures, bone screws, and tissue engineering scaffolds",
            "3D printing filaments",
        ],
    },
    {
        "name": "Nylon-2-Nylon-6",
        "full_name": "Nylon-2-Nylon-6 (Biodegradable Polyamide)",
        "aliases": ["nylon-2-nylon-6", "nylon 2 nylon 6", "nylon-2,6"],
        "type": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "Glycine (H2N-CH2-COOH) + Aminocaproic acid [H2N-(CH2)5-COOH]",
        "properties": [
            "Biodegradable polyamide alternating copolymer",
            "Good tensile strength and environmental degradability",
        ],
        "applications": [
            "Biodegradable surgical sutures and medical threads",
            "Eco-friendly packaging and agricultural films",
        ],
    },
    {
        "name": "PGA",
        "full_name": "Polyglycolic Acid (PGA)",
        "aliases": ["pga", "polyglycolic acid", "polyglycolide"],
        "type": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "Glycolic acid (HO-CH2-COOH)",
        "properties": [
            "High crystallinity and tensile strength",
            "Rapidly hydrolyzable and bioabsorbable inside the human body",
        ],
        "applications": [
            "Absorbable surgical sutures",
            "Bioabsorbable implants and tissue scaffolds",
        ],
    },
]


def find_polymer(query: str) -> dict | None:
    """Find a polymer by exact name, alias, or unambiguous substring match."""
    q = query.strip().lower()
    if not q:
        return None
    for polymer in POLYMERS:
        if q == polymer["name"].lower() or q in polymer["aliases"]:
            return polymer
    matches = [
        p
        for p in POLYMERS
        if q in p["name"].lower() or q in p["full_name"].lower()
    ]
    if len(matches) == 1:
        return matches[0]
    return None


def display_polymer(polymer: dict) -> None:
    """Pretty-print complete information about a polymer."""
    print("\n" + "=" * 66)
    print(f"  {polymer['full_name']}")
    print("=" * 66)
    print(f"Classification    : {polymer['type']}")
    print(f"Biodegradable     : {'Yes (Biodegradable Polymer)' if polymer['biodegradable'] else 'No (Non-Biodegradable)'}")
    print(f"Monomer(s)        : {polymer['monomers']}")
    print("\nImportant Properties:")
    for prop in polymer["properties"]:
        print(f"  - {prop}")
    print("\nEngineering Applications:")
    for app in polymer["applications"]:
        print(f"  - {app}")
    print("=" * 66)


def search_by_name() -> None:
    """Allow the user to type a polymer name and view its details."""
    print("\nAvailable polymers:")
    print(", ".join(p["name"] for p in POLYMERS))
    query = input("\nEnter polymer name: ").strip()
    polymer = find_polymer(query)
    if polymer:
        display_polymer(polymer)
    else:
        print(f"Polymer '{query}' not found in the database. Please check the spelling.")


def select_from_list() -> None:
    """Allow the user to select any polymer by number."""
    print("\n--- Select a Polymer ---")
    for idx, p in enumerate(POLYMERS, start=1):
        tag = "[Biodegradable]" if p["biodegradable"] else f"[{p['type'].split()[0]}]"
        print(f"  {idx:2d}. {p['name']:<28} {tag}")
    raw = input(f"\nEnter number (1-{len(POLYMERS)}): ").strip()
    if raw.isdigit() and 1 <= int(raw) <= len(POLYMERS):
        display_polymer(POLYMERS[int(raw) - 1])
    else:
        print("Invalid selection.")


def list_by_category(biodegradable_only: bool = False) -> None:
    """Display summary table of biodegradable polymers or all polymers grouped by type."""
    if biodegradable_only:
        bio_list = [p for p in POLYMERS if p["biodegradable"]]
        print("\n" + "=" * 78)
        print("                     BIODEGRADABLE POLYMERS")
        print("=" * 78)
        for p in bio_list:
            print(f"- {p['full_name']}")
            print(f"  Monomer(s)  : {p['monomers']}")
            print(f"  Applications: {'; '.join(p['applications'])}")
            print("-" * 78)
    else:
        print("\n" + "=" * 78)
        print(f"{'Polymer':<28} | {'Classification':<34} | {'Biodegradable'}")
        print("-" * 78)
        for p in POLYMERS:
            bio_str = "Yes" if p["biodegradable"] else "No"
            print(f"{p['name']:<28} | {p['type']:<34} | {bio_str}")
        print("=" * 78)


def main() -> None:
    """Main menu for Assignment 4."""
    while True:
        print("\n" + "=" * 60)
        print("   ASSIGNMENT 4: POLYMER CLASSIFICATION & IDENTIFICATION")
        print("=" * 60)
        print("1. Identify Polymer by Name")
        print("2. Select Polymer from List")
        print("3. Identify Biodegradable Polymers Separately")
        print("4. View All Polymers Classification Table")
        print("5. Exit")
        choice = input("\nSelect an option (1-5): ").strip()

        if choice == "1":
            search_by_name()
        elif choice == "2":
            select_from_list()
        elif choice == "3":
            list_by_category(biodegradable_only=True)
        elif choice == "4":
            list_by_category(biodegradable_only=False)
        elif choice == "5":
            print("Exiting Polymer Identification System.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
