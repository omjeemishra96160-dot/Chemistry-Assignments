# BT-101 Engineering Chemistry — Programming Assignments (1–8)

Complete, standalone Python 3 implementations for Programming Assignments 1 through 8, including all primary and additional/extension tasks. Uses only the Python standard library (no external packages required).

## Repository Contents

| File | Assignment | Unit / Topic | Key Features |
| :--- | :--- | :--- | :--- |
| `assignment_01_water_hardness.py` | Assignment 1 | Unit I – Water Chemistry | EDTA titration total hardness ($\text{ppm}$ as $\text{CaCO}_3$), hardness classification, temporary vs. permanent hardness percentage contribution |
| `assignment_02_lime_soda_softening.py` | Assignment 2 | Unit II – Boiler Water Treatment | Theoretical Lime ($\text{Ca(OH)}_2$) and Soda ($\text{Na}_2\text{CO}_3$) requirement calculator, menu-driven guide & comparison of Lime-Soda, Zeolite, and Ion Exchange methods |
| `assignment_03_lubricant_properties.py` | Assignment 3 | Unit III – Lubricants & Lubrication | Kinematic viscosity ratio, ASTM D2270 Viscosity Index (VI) calculator, Flash/Fire point check, Cloud/Pour point display, two-lubricant VI comparator |
| `assignment_04_polymer_identification.py` | Assignment 4 | Unit IV – Polymer & Polymerization | Menu-driven identification of 10 engineering polymers (PVC, PMMA, Teflon, Nylon-6, Nylon-6,6, Polyester, Phenol-formaldehyde, Urea-formaldehyde, Buna-N, Buna-S) plus separate biodegradable polymer identification (PHBV, PLA, Nylon-2-Nylon-6, PGA) |
| `assignment_05_electronic_configuration.py` | Assignment 5 | Unit VII – Periodic Properties | Aufbau electronic configuration ($Z = 1\text{–}118$) with experimental exception notes, period, block, valence electrons, element classification, and database of the first 20 elements |
| `assignment_06_wavelength_frequency.py` | Assignment 6 | IR Spectroscopy | Converts wavelength ($\mu\text{m}$) into frequency ($\nu = c/\lambda$ in $\text{Hz}$ & $\text{THz}$) and wavenumber ($\bar{\nu} = 1/\lambda$ in $\text{cm}^{-1}$ & $\text{m}^{-1}$) |
| `assignment_07_beer_lambert_law.py` | Assignment 7 | UV Spectroscopy | Calculates molar concentration ($c = A/(\varepsilon l)$) and percent transmittance ($\%T$) using Beer-Lambert Law |
| `assignment_08_ir_functional_groups.py` | Assignment 8 | IR Spectroscopy | Menu-driven IR functional group identification from single or multiple wavenumbers using dictionary-based absorption ranges |
| `main.py` | Unified Menu | All Assignments | Single interactive launcher to run any assignment (1–8) |

## Requirements

- Python 3.10 or higher (standard library only; no `pip install` needed).

## How to Run

Run the unified menu launcher to access all 8 assignments:

```bash
python3 main.py
```

Or run any assignment individually:

```bash
python3 assignment_01_water_hardness.py
python3 assignment_02_lime_soda_softening.py
python3 assignment_03_lubricant_properties.py
python3 assignment_04_polymer_identification.py
python3 assignment_05_electronic_configuration.py
python3 assignment_06_wavelength_frequency.py
python3 assignment_07_beer_lambert_law.py
python3 assignment_08_ir_functional_groups.py
```
