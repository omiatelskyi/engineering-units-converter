# Engineering Units Converter

A small, carefully documented Python library for converting engineering
units — length, pressure, power, torque, flow and temperature — with a
single consistent API, full test coverage of every conversion pair, and
contribution documentation for new contributors.

## Usage
```python
from units import convert
print(convert(101.325, "kPa", "psi"))     # 14.6959
print(convert(75, "kW", "hp"))            # 100.577
print(convert(20, "C", "F"))              # 68.0
```

## Contributing
See CONTRIBUTING.md — how to add a unit, how to add a test, and the
review checklist. Every conversion ships with a test against a known
reference value.

## Tests
```bash
python -m unittest discover -v
```

## Author
Oleksii Miatelskyi — Mechanical Engineer, Port Alberni, BC, Canada.
