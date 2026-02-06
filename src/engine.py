from .constants import WAVE_CONFIG, WORKOUT_A_TYPE, WORKOUT_B_TYPE, EXERCISE_ARRAYS

class SessionManager:
    def __init__(self, session_id=1):
        self.session_id = session_id
        
    def get_wave_info(self):
        # Buffer Week Logic: row > 24
        if self.session_id > 24:
            return 0, {"Name": "BUFFER WEEK: Catch-up or Rest", "Reps": "N/A", "Rest": "N/A"}

        # Wave = ((Current_Session_ID - 1) % 4) + 1
        wave_num = ((self.session_id - 1) % 4) + 1
        return wave_num, WAVE_CONFIG[wave_num]
    
    def get_workout_type(self):
        if self.session_id > 24:
            return "BUFFER", "Awaiting Reset Command"

        # Odd = A, Even = B
        if self.session_id % 2 != 0:
            return "A", WORKOUT_A_TYPE
        else:
            return "B", WORKOUT_B_TYPE

    def advance_session(self):
        # Standard advancement
        self.session_id += 1

    def triage_skip(self):
        # 48-Hour Triage: Skip current row
        self.session_id += 1
        return f"TRIAGE EXECUTED. Session Skipped. New Session: {self.session_id}"

    def reset_cycle(self):
        self.session_id = 1

    def get_target(self, slot_key, wave_num):
        """
        Determines the target reps for a specific slot.
        Logic:
        - If Slot is Primer (1A/1B): Use PRIMER_REPS_CONFIG[wave]
        - Else: Use WAVE_CONFIG[wave]["Reps"]
        """
        if wave_num not in WAVE_CONFIG:
             # Buffer or unknown
             return "N/A"

        from .constants import PRIMER_REPS_CONFIG
        
        if slot_key in ["1A", "1B"]:
            return PRIMER_REPS_CONFIG.get(wave_num, 3)
        else:
            return WAVE_CONFIG[wave_num]["Reps"]

class Odometer:
    def __init__(self):
        # 11 Independent pointers, 0-indexed
        # Keys are "1A", "1B", "2", ... "10"
        self.arrays = EXERCISE_ARRAYS
        self.pointers = {k: 0 for k in self.arrays.keys()}
        
    def get_exercise(self, slot_key):
        # Ensure key matches string format if int passed
        if isinstance(slot_key, int):
            slot_key = str(slot_key)
            
        if slot_key not in self.arrays:
            return f"INVALID SLOT: {slot_key}"
        
        pointer = self.pointers[slot_key]
        array = self.arrays[slot_key]
        
        if not array:
             return "EMPTY ARRAY"

        # Odometer Logic: 
        # "Increments only when an exercise from that array is logged."
        # Here we just READ the current one.
        exercise_index = pointer % len(array)
        return array[exercise_index]
        
    def increment_pointer(self, slot_key):
        if isinstance(slot_key, int):
            slot_key = str(slot_key) 
            
        if slot_key in self.pointers:
            self.pointers[slot_key] += 1
            
    def get_pointer_state(self):
        return self.pointers

class Engine:
    def __init__(self):
        self.session_manager = SessionManager()
        self.odometer = Odometer()
        
    def check_triage(self, last_session_hours):
        """
        The 48-Hour Triage: If > 48h, skip row.
        """
        try:
            hours = float(last_session_hours)
            if hours > 48:
                return True, self.session_manager.triage_skip()
            return False, "Standard Interval"
        except ValueError:
            return False, "Invalid Time Input"

    def get_session_plan(self):
        """
        Constructs the plan for the current session.
        Auto-determines slots based on A/B logic.
        """
        type_code, type_name = self.session_manager.get_workout_type()
        
        if type_code == "BUFFER":
            return [{"Slot": "BUFFER", "Exercise": "Rest or Reset Required"}]

        # SLOT MAPPING LOGIC
        # Workout A (Pull/Hinge): Primer 1B, then Pull/Hinge Arrays
        # Workout B (Push/Squat): Primer 1A, then Push/Squat Arrays
        
        slots = []
        
        if type_code == "A":
            # Pull/Hinge Focus
            slots = ["1B", "3", "7", "5", "8", "10"] 
            
        else: # B
            # Push/Squat Focus
            slots = ["1A", "2", "6", "4", "9", "10"]

        plan = []
        for key in slots:
            exercise = self.odometer.get_exercise(key)
            plan.append({"Slot": key, "Exercise": exercise})
            
        return plan

    def validate_handshake(self, user_input):
        # Expect "Weight x Reps" format
        try:
            if 'x' not in user_input.lower():
                return False
            parts = user_input.lower().split('x')
            if len(parts) != 2:
                return False
            weight = float(parts[0].strip())
            reps = int(parts[1].strip())
            return True
        except ValueError:
            return False
            
        return f"[SAVE_STATE: Session={s_id}, Wave={w_str}, Pointers={pointers}]"

    def generate_event_horizon(self, session_id, completed_slot, completed_exercise, next_slot, next_exercise, remaining_slots, user_note="N/A"):
        """
        Generates the Mandatory Layout: "The Event Horizon" with Comment.
        """
        pointers = self.odometer.get_pointer_state()
        
        horizon = [
            "*** LOGGED & VERIFIED ***",
            "******************************",
            f"[CHECKPOINT: Session={session_id}, Slot={completed_slot} COMPLETE. NEXT: {next_slot} ({next_exercise})]",
            f"COMMENT: {user_note}",
            f"REMAINING SEQUENCE: {remaining_slots}",
            f"POINTERS: {pointers}",
            "******************************"
        ]
        return "\n".join(horizon)
