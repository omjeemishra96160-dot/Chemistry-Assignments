#!/usr/bin/env python3
"""
Assignment 6: Wavelength to Frequency Conversion
Objective: Convert wavelength (in micrometres) into frequency and wavenumber
           used in IR spectroscopy.

Formulae:
    nu     = c / lambda       (Frequency in Hz)
    nu_bar = 1 / lambda       (Wavenumber in cm^-1 and m^-1)
Where:
    c      = 3.0 x 10^8 m/s   (Speed of light)
    lambda = Wavelength in metres (1 micrometre = 10^-6 m = 10^-4 cm)
"""

SPEED_OF_LIGHT_M_S = 3.0e8  # m/s


def convert_wavelength(wavelength_um: float) -> dict[str, float]:
    """
    Convert wavelength in micrometres (um) to frequency and wavenumber.

    Returns dictionary containing:
        wavelength_m, frequency_hz, frequency_thz, wavenumber_cm_inv, wavenumber_m_inv
    """
    if wavelength_um <= 0:
        raise ValueError("Wavelength must be greater than zero.")

    wavelength_m = wavelength_um * 1e-6
    wavelength_cm = wavelength_um * 1e-4

    frequency_hz = SPEED_OF_LIGHT_M_S / wavelength_m
    frequency_thz = frequency_hz / 1e12
    wavenumber_cm_inv = 1.0 / wavelength_cm
    wavenumber_m_inv = 1.0 / wavelength_m

    return {
        "wavelength_um": wavelength_um,
        "wavelength_m": wavelength_m,
        "frequency_hz": frequency_hz,
        "frequency_thz": frequency_thz,
        "wavenumber_cm_inv": wavenumber_cm_inv,
        "wavenumber_m_inv": wavenumber_m_inv,
    }


def get_positive_float(prompt: str) -> float:
    """Prompt until a strictly positive float is entered."""
    while True:
        try:
            val = float(input(prompt).strip())
            if val <= 0:
                print("Error: Wavelength must be greater than zero.")
                continue
            return val
        except ValueError:
            print("Error: Please enter a valid numerical value.")


def main() -> None:
    """Main program loop for Assignment 6."""
    while True:
        print("\n" + "=" * 58)
        print("   ASSIGNMENT 6: WAVELENGTH TO FREQUENCY & WAVENUMBER")
        print("=" * 58)
        print("1. Convert Wavelength (micrometres) to Frequency & Wavenumber")
        print("2. Exit")
        choice = input("\nSelect an option (1-2): ").strip()

        if choice == "1":
            wavelength_um = get_positive_float("\nEnter wavelength (in micrometres, µm): ")
            res = convert_wavelength(wavelength_um)

            print("\n" + "=" * 58)
            print("             IR SPECTROSCOPY CONVERSION RESULT")
            print("=" * 58)
            print(f"Wavelength (λ)         : {res['wavelength_um']:.4f} µm ({res['wavelength_m']:.4e} m)")
            print(f"Speed of Light (c)     : {SPEED_OF_LIGHT_M_S:.2e} m/s")
            print(f"Frequency (ν = c/λ)    : {res['frequency_hz']:.4e} Hz ({res['frequency_thz']:.4f} THz)")
            print(f"Wavenumber (ν̄ = 1/λ)   : {res['wavenumber_cm_inv']:.2f} cm⁻¹ ({res['wavenumber_m_inv']:.4e} m⁻¹)")
            print("=" * 58)
        elif choice == "2":
            print("Exiting Wavelength Conversion Program.")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
