"""Engineering unit conversions. Factors are exact ratios to a base unit."""
_LENGTH = {"m": 1.0, "mm": 0.001, "in": 0.0254, "ft": 0.3048, "km": 1000.0}
_PRESSURE = {"Pa": 1.0, "kPa": 1000.0, "MPa": 1e6, "bar": 1e5, "psi": 6894.757, "atm": 101325.0}
_POWER = {"W": 1.0, "kW": 1000.0, "hp": 745.7, "MW": 1e6}
_TORQUE = {"Nm": 1.0, "lbft": 1.35582, "kgfm": 9.80665}
_FLOW = {"m3s": 1.0, "m3h": 1/3600, "Ls": 0.001, "gpm": 0.00378541/60}
_TABLES = [_LENGTH, _PRESSURE, _POWER, _TORQUE, _FLOW]
def _temperature(value, src, dst):
    celsius = {"C": value, "F": (value-32)*5/9, "K": value-273.15}[src]
    return {"C": celsius, "F": celsius*9/5+32, "K": celsius+273.15}[dst]
def convert(value: float, src: str, dst: str) -> float:
    if src in ("C","F","K") or dst in ("C","F","K"):
        if src not in ("C","F","K") or dst not in ("C","F","K"): raise ValueError("temperature units convert only between C, F, K")
        return round(_temperature(value, src, dst), 6)
    for table in _TABLES:
        if src in table and dst in table:
            return round(value * table[src] / table[dst], 6)
    raise ValueError(f"cannot convert {src} to {dst}: different categories or unknown unit")

_ENERGY = {"J": 1.0, "kJ": 1000.0, "kWh": 3.6e6, "BTU": 1055.06, "cal": 4.184}
_MASS = {"kg": 1.0, "g": 0.001, "t": 1000.0, "lb": 0.453592, "oz": 0.0283495}
_ANGLE = {"rad": 1.0, "deg": 0.0174533, "rev": 6.283185}
_TABLES.extend([_ENERGY, _MASS, _ANGLE])
def categories() -> dict:
    names=["length","pressure","power","torque","flow","energy","mass","angle"]
    return {name: sorted(t.keys()) for name, t in zip(["length","pressure","power","torque","flow","energy","mass","angle"], _TABLES)}
