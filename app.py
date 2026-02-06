import streamlit as st
import time
from src.storage import StorageManager
from src.engine import Engine

# --- CONFIG ---
st.set_page_config(page_title="Antigravity v1.0", page_icon="🏋️‍♂️", layout="centered")

# CSS for Mobile
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            .block-container {padding-top: 1rem; padding-bottom: 2rem;}
            div.stButton > button:first-child {
                width: 100%;
                height: 3em; 
                font-weight: bold;
            }
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# --- INITIALIZATION ---
if 'storage' not in st.session_state:
    st.session_state.storage = StorageManager()

if 'odometer_data' not in st.session_state:
    st.session_state.odometer_data = st.session_state.storage.load_odometer()

# Hydrate Engine
engine = Engine()
engine.session_manager.session_id = st.session_state.odometer_data['session_id']
engine.odometer.pointers = st.session_state.odometer_data['pointers']

# Session Plan
if 'plan' not in st.session_state:
    st.session_state.plan = engine.get_session_plan()
    st.session_state.wave_num, st.session_state.wave_info = engine.session_manager.get_wave_info()
    st.session_state.workout_type, _ = engine.session_manager.get_workout_type()

# Workflow State
if 'current_slot_index' not in st.session_state:
    st.session_state.current_slot_index = 0
if 'current_set' not in st.session_state:
    st.session_state.current_set = 1
if 'input_stage' not in st.session_state:
    st.session_state.input_stage = "WEIGHT" # WEIGHT -> REPS -> REST -> (Next Set)
if 'set_logs' not in st.session_state:
    st.session_state.set_logs = []
if 'temp_weight' not in st.session_state:
    st.session_state.temp_weight = ""

# --- HELPER FUNCTIONS ---
def get_current_slot_data():
    idx = st.session_state.current_slot_index
    if idx < len(st.session_state.plan):
        return st.session_state.plan[idx]
    return None

def save_and_advance_set(weight, reps):
    st.session_state.set_logs.append(f"{weight}x{reps}")
    st.session_state.current_set += 1
    st.session_state.input_stage = "WEIGHT"
    st.session_state.temp_weight = "" # Reset temp
    
    # Auto-Timer (Non-blocking visual, realistically just a placeholder in Streamlit unless complex)
    # in v1.5.8, we just show rest time.
    
def complete_slot(user_note):
    # Log to History
    slot_data = get_current_slot_data()
    sets = st.session_state.set_logs
    
    # Pad sets if needed (though logic enforces 3)
    s1 = sets[0] if len(sets) > 0 else ""
    s2 = sets[1] if len(sets) > 1 else ""
    s3 = sets[2] if len(sets) > 2 else ""
    
    st.session_state.storage.log_workout(
        session_id=engine.session_manager.session_id,
        wave=st.session_state.wave_num,
        slot=slot_data['Slot'],
        exercise=slot_data['Exercise'],
        set1=s1, set2=s2, set3=s3,
        note=user_note
    )
    
    # Increment Pointer
    engine.odometer.increment_pointer(slot_data['Slot'])
    st.session_state.odometer_data['pointers'] = engine.odometer.pointers
    st.session_state.storage.save_odometer(st.session_state.odometer_data)
    
    # Advance Slot
    st.session_state.current_slot_index += 1
    st.session_state.current_set = 1
    st.session_state.set_logs = []
    st.session_state.input_stage = "WEIGHT"
    if st.session_state.current_slot_index >= len(st.session_state.plan):
        st.session_state.input_stage = "SESSION_COMPLETE"

# --- UI RENDERING ---

# Header
progress = st.session_state.current_slot_index / len(st.session_state.plan)
st.progress(progress)
st.caption(f"Session {engine.session_manager.session_id} | Wave {st.session_state.wave_num} ({st.session_state.wave_info['Name']})")

slot_data = get_current_slot_data()

if st.session_state.input_stage == "SESSION_COMPLETE":
    st.success("SESSION COMPLETE")
    st.balloons()
    if st.button("Download History CSV"):
        df = st.session_state.storage.get_history()
        st.download_button("Download", df.to_csv(index=False), "workout_history.csv", "text/csv")
    
    if st.button("Start Next Session (Advance ID)"):
        # Advance ID
        st.session_state.odometer_data['session_id'] += 1
        st.session_state.storage.save_odometer(st.session_state.odometer_data)
        # Clear State
        for key in ['plan', 'current_slot_index', 'current_set', 'input_stage', 'set_logs']:
            del st.session_state[key]
        st.experimental_rerun()

elif slot_data:
    # SLOT INFO
    st.subheader(f"{slot_data['Slot']}: {slot_data['Exercise']}")
    
    target_reps = engine.session_manager.get_target(slot_data['Slot'], st.session_state.wave_num)
    rest_time = st.session_state.wave_info['Rest']
    
    # GHOST
    last_lift = st.session_state.storage.get_last_lift(slot_data['Exercise'])
    if last_lift:
        st.info(f"👻 {last_lift}")
    else:
        st.markdown("*First attempt recorded.*")

    # SET INFO
    st.write(f"**SET {st.session_state.current_set} of 3** | Target: **{target_reps}** | Rest: **{rest_time}**")

    # --- TURN-BASED HANDSHAKE ---
    
    if st.session_state.input_stage == "WEIGHT":
        with st.form("weight_form"):
            w_input = st.text_input("WEIGHT?", key="w_in")
            submitted = st.form_submit_button("HALT (Submit Weight)")
            if submitted:
                if w_input:
                    st.session_state.temp_weight = w_input
                    st.session_state.input_stage = "REPS"
                    st.experimental_rerun()
                else:
                    st.warning("Enter Weight.")

    elif st.session_state.input_stage == "REPS":
        st.write(f"Set {st.session_state.current_set} Weight: **{st.session_state.temp_weight}**")
        with st.form("reps_form"):
            r_input = st.text_input("ACTUAL REPS?", key="r_in")
            submitted = st.form_submit_button("LOG REPS")
            if submitted:
                if r_input:
                    # Log result
                    save_and_advance_set(st.session_state.temp_weight, r_input)
                    
                    # Logic: If Set 3 done, Go to Summary
                    if st.session_state.current_set > 3:
                        st.session_state.input_stage = "SUMMARY"
                    else:
                        st.session_state.input_stage = "REST"
                    st.experimental_rerun()
                else:
                    st.warning("Enter Reps.")

    elif st.session_state.input_stage == "REST":
        st.success(f"SET {st.session_state.current_set - 1} COMPLETE.")
        st.info(f"⏳ **REST: {rest_time}**")
        
        # Placeholder for real timer if needed, simplified for v1.0
        if st.button("BEGIN NEXT SET"):
            st.session_state.input_stage = "WEIGHT"
            st.experimental_rerun()

    elif st.session_state.input_stage == "SUMMARY":
        st.divider()
        st.subheader("VERTICAL SUMMARY")
        st.markdown(f"**{slot_data['Exercise']}**")
        for i, log in enumerate(st.session_state.set_logs):
            st.text(f"SET {i+1}: {log}")
            
        with st.form("summary_form"):
            user_note = st.text_input("POST COMMENT? (Optional)", value="N/A")
            submitted = st.form_submit_button("ADVANCE (Autopilot)")
            if submitted:
                complete_slot(user_note)
                st.experimental_rerun()

# Sidebar Debug
with st.sidebar:
    st.write("DEBUG STATE")
    st.json(st.session_state.set_logs)
    if st.button("Hard Reset"):
        st.session_state.clear()
        st.experimental_rerun()
