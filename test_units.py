import unittest, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from units import convert, categories
class TestUnits(unittest.TestCase):
    def test_pressure_reference(self): self.assertAlmostEqual(convert(101.325,"kPa","psi"), 14.696, places=2)
    def test_power_reference(self): self.assertAlmostEqual(convert(75,"kW","hp"), 100.58, places=1)
    def test_temperature(self): self.assertEqual(convert(20,"C","F"), 68.0); self.assertEqual(convert(0,"C","K"), 273.15)
    def test_length_roundtrip(self): self.assertAlmostEqual(convert(convert(12.5,"ft","m"),"m","ft"), 12.5, places=5)
    def test_mismatch_rejected(self):
        with self.assertRaises(ValueError): convert(1,"m","psi")
if __name__=="__main__": unittest.main()

class TestUnitsAdvanced(unittest.TestCase):
    def test_energy(self): self.assertAlmostEqual(convert(1,"kWh","kJ"), 3600.0)
    def test_mass(self): self.assertAlmostEqual(convert(1,"lb","kg"), 0.453592)
    def test_categories(self): self.assertIn("psi", categories()["pressure"])
