import unittest
from digital_controller import digital_controller

class TestDigitalController(unittest.TestCase):
    def test_run_when_all_required_conditions_are_met(self):
        self.assertEqual(digital_controller(1, 1, 0, 0)["RUN"], 1)

    def test_disabled_system_does_not_run(self):
        self.assertEqual(digital_controller(0, 1, 0, 0)["RUN"], 0)

    def test_stop_overrides_start(self):
        self.assertEqual(digital_controller(1, 1, 1, 0)["RUN"], 0)

    def test_fault_stops_system_and_activates_alarm(self):
        result = digital_controller(1, 1, 0, 1)
        self.assertEqual(result["RUN"], 0)
        self.assertEqual(result["ALARM"], 1)
        self.assertEqual(result["STATUS"], "FAULT")

    def test_start_off_means_waiting(self):
        result = digital_controller(1, 0, 0, 0)
        self.assertEqual(result["RUN"], 0)
        self.assertEqual(result["STATUS"], "READY - WAITING FOR START")

    def test_invalid_input_is_rejected(self):
        with self.assertRaises(ValueError):
            digital_controller(2, 1, 0, 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
