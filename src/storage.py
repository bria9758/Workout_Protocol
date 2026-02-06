import json
import csv
import os
import pandas as pd
from datetime import datetime

DATA_DIR = "data"
ODOMETER_FILE = os.path.join(DATA_DIR, "odometer.json")
HISTORY_FILE = os.path.join(DATA_DIR, "history.csv")

class StorageManager:
    def __init__(self):
        self._ensure_data_dir()
        self._ensure_odometer()
        self._ensure_history()

    def _ensure_data_dir(self):
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)

    def _ensure_odometer(self):
        if not os.path.exists(ODOMETER_FILE):
            # Default State
            default_state = {
                "session_id": 1,
                "pointers": {
                    "1A": 0, "1B": 0, "2": 0, "3": 0, "4": 0, 
                    "5": 0, "6": 0, "7": 0, "8": 0, "9": 0, "10": 0
                }
            }
            self.save_odometer(default_state)

    def _ensure_history(self):
        if not os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, mode='w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["Date", "SessionID", "Wave", "Slot", "Exercise", "Set1", "Set2", "Set3", "Note"])

    def load_odometer(self):
        with open(ODOMETER_FILE, 'r') as f:
            return json.load(f)

    def save_odometer(self, state):
        with open(ODOMETER_FILE, 'w') as f:
            json.dump(state, f, indent=4)

    def log_workout(self, session_id, wave, slot, exercise, set1, set2, set3, note):
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(HISTORY_FILE, mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([date_str, session_id, wave, slot, exercise, set1, set2, set3, note])

    def get_history(self):
        if os.path.exists(HISTORY_FILE):
            return pd.read_csv(HISTORY_FILE)
        return pd.DataFrame()

    def get_last_lift(self, exercise):
        """Ghost Feature: Returns 'Weight x Reps' string from last session or None."""
        df = self.get_history()
        if df.empty:
            return None
        
        # Filter by exercise
        ex_history = df[df['Exercise'] == exercise]
        if ex_history.empty:
            return None
            
        # Get last row
        last_row = ex_history.iloc[-1]
        
        # Prefer Set 3 (Top Set), else Set 1
        # Format assumed: "225x5"
        return f"Last: {last_row['Set3']} (Session {last_row['SessionID']})"
