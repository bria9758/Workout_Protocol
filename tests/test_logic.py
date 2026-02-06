import unittest
import sys
import os

# Ensure src can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.engine import SessionManager, Odometer, Engine

class TestProtocolLogic(unittest.TestCase):
    def test_wave_modulo(self):
        # Wave = ((Session - 1) % 4) + 1
        sm = SessionManager(session_id=1)
        self.assertEqual(sm.get_wave_info()[0], 1)
        
        sm = SessionManager(session_id=2)
        self.assertEqual(sm.get_wave_info()[0], 2)
        
        sm = SessionManager(session_id=4)
        self.assertEqual(sm.get_wave_info()[0], 4)
        
        sm = SessionManager(session_id=5)
        self.assertEqual(sm.get_wave_info()[0], 1)
        
    def test_matrix_logic(self):
        # Odd = A, Even = B
        sm = SessionManager(session_id=1)
        self.assertEqual(sm.get_workout_type()[0], "A")
        
        sm = SessionManager(session_id=2)
        self.assertEqual(sm.get_workout_type()[0], "B")
        
        sm = SessionManager(session_id=24)
        self.assertEqual(sm.get_workout_type()[0], "B")
        
    def test_odometer_independence(self):
        odo = Odometer()
        # Initial state
        self.assertEqual(odo.pointers[1], 0)
        self.assertEqual(odo.pointers[2], 0)
        
        # Increment slot 1 only
        odo.increment_pointer(1)
        self.assertEqual(odo.pointers[1], 1)
        self.assertEqual(odo.pointers[2], 0)
        
        # Get exercise from incremented slot
        ex = odo.get_exercise(1)
        expected = "Slot_1_Exercise_2" # 0-indexed array, so index 1 is item 2
        # My placeholder generator: [f"Slot_{i}_Exercise_{j}" for j in range(1, 6)]
        # Index 0 -> Ex 1
        # Index 1 -> Ex 2
        self.assertEqual(ex, expected)
        
    def test_handshake(self):
        eng = Engine()
        self.assertTrue(eng.validate_handshake("225x5"))
        self.assertTrue(eng.validate_handshake("100 X 10"))
        self.assertFalse(eng.validate_handshake("Just text"))
        
if __name__ == '__main__':
    unittest.main()
