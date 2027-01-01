"""Five illustrative hydrogen screening calculations inspired by Italian projects."""

import math


def _nonnegative(*values):
    if any(not math.isfinite(v) or v < 0 for v in values):
        raise ValueError("Inputs must be finite and non-negative")


def solar_hydrogen(pv_mw, yield_kwh_per_kw, electrolyzer_mw=10, hours=4000, kwh_per_kg=52):
    """Upper bound in t/year, assuming solar and electrolyzer operation align perfectly."""
    _nonnegative(pv_mw, yield_kwh_per_kw, electrolyzer_mw, hours, kwh_per_kg)
    if kwh_per_kg == 0 or hours > 8760:
        raise ValueError("Specific electricity must be positive and hours cannot exceed a year")
    solar_kwh = pv_mw * 1000 * yield_kwh_per_kw
    plant_kwh = electrolyzer_mw * 1000 * hours
    return min(solar_kwh, plant_kwh) / kwh_per_kg / 1000


def rail_demand(trains, km_per_day, kg_per_km, days=330):
    """Annual hydrogen demand in tonnes for a fleet of trains."""
    _nonnegative(trains, km_per_day, kg_per_km, days)
    if trains != int(trains) or days > 365:
        raise ValueError("Fleet must be a whole number and operating days cannot exceed 365")
    return trains * km_per_day * kg_per_km * days / 1000


def bus_demand(buses, km_per_day, kg_per_100km):
    """Daily hydrogen demand in kilograms for a fleet of buses."""
    _nonnegative(buses, km_per_day, kg_per_100km)
    if buses != int(buses):
        raise ValueError("Fleet must be a whole number")
    return buses * km_per_day * kg_per_100km / 100


def vessel_hydrogen(electric_kwh, fuel_cell_efficiency, lhv_kwh_per_kg=33.33):
    """Hydrogen in kg for a vessel's net electric propulsion demand."""
    _nonnegative(electric_kwh, fuel_cell_efficiency, lhv_kwh_per_kg)
    if not 0 < fuel_cell_efficiency <= 1 or lhv_kwh_per_kg == 0:
        raise ValueError("Efficiency must be in (0, 1] and LHV must be positive")
    return electric_kwh / (fuel_cell_efficiency * lhv_kwh_per_kg)


def water_need(electrolyzer_mw, hours, litres_per_kg, kwh_per_kg=52):
    """Annual process water in cubic metres, using an assumed gross water factor."""
    _nonnegative(electrolyzer_mw, hours, litres_per_kg, kwh_per_kg)
    if hours > 8760 or kwh_per_kg == 0:
        raise ValueError("Specific electricity must be positive and hours cannot exceed a year")
    kg = electrolyzer_mw * 1000 * hours / kwh_per_kg
    return kg * litres_per_kg / 1000


if __name__ == "__main__":
    print(f"Mantova solar upper bound: {solar_hydrogen(13, 1500):.1f} t H2/year")
    print(f"Valcamonica trains: {rail_demand(14, 300, .22):.1f} t H2/year")
    print(f"Mantova buses: {bus_demand(6, 250, 8):.1f} kg H2/day")
    print(f"Mantova vessel: {vessel_hydrogen(600, .5):.1f} kg H2/day")
    print(f"Apulia water: {water_need(160, 4000, 12):,.0f} m3/year")
