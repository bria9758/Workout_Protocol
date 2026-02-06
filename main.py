from src.engine import Engine
import sys

def main():
    engine = Engine()
    
    # --- I. INITIALIZATION ---
    # Triage Check (Simulation)
    if len(sys.argv) > 1:
        try:
            hours_since = float(sys.argv[1])
            is_triage, msg = engine.check_triage(hours_since)
            if is_triage:
                print(f"*** {msg} ***")
        except:
            pass
            
    session_id = engine.session_manager.session_id
    wave_num, wave_info = engine.session_manager.get_wave_info()
    type_code, type_name = engine.session_manager.get_workout_type()
    
    if type_code == "BUFFER":
        print(f"SESSION: {session_id} [BUFFER WEEK]")
        print("Status: Catch-up or Rest. Reset Required.")
        return

    # --- II. FULL PREVIEW (UI RULE) ---
    print("=" * 60)
    print(f"ANTIGRAVITY ENGINE v1.5.1 | SESSION {session_id}")
    print(f"WAVE {wave_num}: {wave_info['Name']} | TARGET: {wave_info['Reps']}")
    print(f"WORKOUT {type_code}: {type_name}")
    print("=" * 60)
    
    plan = engine.get_session_plan()
    if not plan:
        print("SYSTEM ERROR: No Plan Generated.")
        return

    print("PRE-FLIGHT MANIFEST:")
    print(f"{'SLOT':<6} | {'EXERCISE':<30} | {'TARGET':<10} | {'REST'}")
    print("-" * 60)
    
    # Display Table
    for item in plan:
        slot = item['Slot']
        exercise = item['Exercise']
        target_reps = engine.session_manager.get_target(slot, wave_num)
        rest = wave_info['Rest']
        print(f"{slot:<6} | {exercise:<30} | {str(target_reps):<10} | {rest}")
        
    print("-" * 60)
    
    # --- III. READINESS GATE ---
    ready = input("PRE-FLIGHT COMPLETE. READY? [Y/N]: ")
    if ready.lower() != 'y':
        print("Session Aborted.")
        return

    # --- IV. EXECUTION (STREAMLINED STATE MACHINE) ---
    total_slots = len(plan)
    
    for i, item in enumerate(plan):
        slot = item['Slot']
        exercise = item['Exercise']
        target_reps = engine.session_manager.get_target(slot, wave_num)
        rest_timer = wave_info['Rest']
        
        # Determine Next Slot for Event Horizon
        next_slot_idx = i + 1
        if next_slot_idx < total_slots:
            next_item = plan[next_slot_idx]
            next_s = next_item['Slot']
            next_e = next_item['Exercise']
        else:
            next_s = "COMPLETE"
            next_e = "Session Done"
            
        remaining = [p['Slot'] for p in plan[i+1:]]
        
        # TRANSITION TO SLOT
        print("\n" + f">>> BEGIN SLOT {slot}: {exercise}")
        
        slot_results = []
        
        # --- SETS 1 & 2 (FAST) ---
        for set_num in [1, 2]:
            # Prompt 1: Set + Ex + Weight (Turn-Based Step 1)
            weight = input(f"SET {set_num}: {exercise}. WEIGHT? ")
            # Prompt 2: Target + Log Reps (Turn-Based Step 2)
            reps = input(f"TARGET: {target_reps}. LOG ACTUAL REPS. ")
            
            slot_results.append(f"{weight}x{reps}")
            print(f"*** REST: {rest_timer} ***")
            print("... Next Set ...\n")
            
        # --- SET 3 (THE CLOSER) ---
        set_num = 3
        # Prompt 1:
        weight = input(f"SET {set_num}: {exercise}. WEIGHT? ")
        # Prompt 2:
        reps = input(f"TARGET: {target_reps}. LOG ACTUAL REPS. ")
        slot_results.append(f"{weight}x{reps}")
        
        # Display Summary (Block Format v1.5.8)
        print(f"\nSUMMARY: {exercise}")
        for idx, result in enumerate(slot_results):
            print(f"SET {idx+1}: {result}\n")
        
        # Post-Slot Comment
        user_note = input(f"** POST {exercise} COMMENT? ** (Enter note or N/A) > ")
        if user_note.strip() == "":
            user_note = "N/A"
            
        # Update Odometer
        engine.odometer.increment_pointer(slot)
        
        # Output Event Horizon
        horizon = engine.generate_event_horizon(
            session_id=session_id,
            completed_slot=slot,
            completed_exercise=exercise,
            next_slot=next_s,
            next_exercise=next_e,
            remaining_slots=remaining,
            user_note=user_note
        )
        print("\n" + horizon + "\n")

    # End of Session
    print("SESSION COMPLETE. SYSTEM SAVED.")

if __name__ == "__main__":
    main()
