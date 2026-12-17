import unittest
from patterns.log_processor import LogProcessor

class TestLogProcessor (unittest.TestCase):

    def test_window_allow_suppress_reallow(self):
        lp = LogProcessor()

        self.assertTrue(lp.process_logs((5,"disk_full")))
        self.assertFalse(lp.process_logs((10,"disk_full")))
        self.assertTrue(lp.process_logs((15,"disk_full")))

        self.assertEqual(lp.message_dict, {"disk_full": 15})


    def test_empty_stream(self):
        lp = LogProcessor()

        log_entries = []
        results = [lp.process_logs(log) for log in log_entries]

        self.assertEqual(results, [])
        self.assertEqual(len(lp.message_dict), 0)
        self.assertEqual(lp.message_dict, {})

if __name__ == "__main__":
    unittest.main()        


# Execute test cases as follows:
# cd python
# python -m unittest patterns.tests.test_log_processor -v    