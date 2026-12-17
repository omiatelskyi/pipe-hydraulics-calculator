import unittest, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hydraulics import PipeInput, analyse

class TestHydraulics(unittest.TestCase):
    def test_turbulent_water(self):
        r = analyse(PipeInput(54,150,220,0.045,998,1.0,18.0))
        self.assertEqual(r.regime, "turbulent")
        self.assertGreater(r.velocity_ms, 0.7); self.assertLess(r.velocity_ms, 1.0)
        self.assertGreater(r.total_head_m, 18.0)
    def test_laminar(self):
        r = analyse(PipeInput(0.5,25,10,0.045,900,200.0))
        self.assertEqual(r.regime, "laminar")
    def test_more_flow_more_loss(self):
        a = analyse(PipeInput(30,150,220,0.045,998,1.0))
        b = analyse(PipeInput(60,150,220,0.045,998,1.0))
        self.assertGreater(b.friction_head_m, a.friction_head_m)
if __name__ == "__main__":
    unittest.main()
