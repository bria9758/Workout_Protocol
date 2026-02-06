
# Antigravity Fitness Protocol - Constants

# Wave Modulo Logic
# Wave = ((Current_Session_ID - 1) % 4) + 1
WAVE_CONFIG = {
    1: {"Name": "Endurance", "Reps": "15-20", "Rest": "30s"},
    2: {"Name": "Power", "Reps": "1-3", "Rest": "3m+"},
    3: {"Name": "Hypertrophy", "Reps": "8-12", "Rest": "60-90s"},
    4: {"Name": "Strength", "Reps": "4-7", "Rest": "90-120s"}
}

# Primer Rep Logic
# Overrides Volume Zone for Slots 1A/1B
# Odd Waves (1,3) = 3 Reps (Velocity)
# Even Waves (2,4) = 5 Reps (Capacity/Warmup)
PRIMER_REPS_CONFIG = {
    1: 3,
    2: 5,
    3: 3,
    4: 5
}

# 24-Row Matrix Logic
# Odd = Workout A, Even = Workout B
WORKOUT_A_TYPE = "Pull/Hinge"
WORKOUT_B_TYPE = "Push/Squat"

# Rolling Odometer - 11 Independent Exercise Arrays
EXERCISE_ARRAYS = {
    # 1A: Push Primers (Workout B)
    "1A": ["Power Clean", "Power Snatch", "Hang Clean", "Clean High Pull", "Snatch High Pull", "SA Clean (Lever)", "M. Snatch", "Clean Pull", "Snatch Pull", "DB Snatch", "Narrow Snatch", "Lever Snatch", "Lever High", "SA Clean (Bar)", "Clean & Press"],
    
    # 1B: Pull Primers (Workout A)
    "1B": ["Squat Jump", "Hang Jump", "Box Jump", "Push Press", "Lever Squat Jump", "Med Ball Slam", "Broad Jump", "Vertical Jump", "KB Swing (Power)", "Med Ball Chest Pass", "Speed Squat (Band)", "Clapping Pushup", "Thruster (Explosive)", "Jump Rope (Double Unders)", "Explosive Step Up"],
    
    # 2: Knee Dominate
    "2": ["Back Squat", "Front Squat", "Wide-Stance Squat", "Split Squat", "Bulg. Split Squat", "Drop Lunge", "Step Up", "Lateral Step Up", "Side Squat", "Single Leg Squats", "Fwd/Rev Lunge", "Belt Squat (MD)", "Hack Squat (MD)", "Box Squat (MD)", "Lever Fwd Lunge", "Lever Rev Lunge", "Marching (MD)", "Hatfield Squat", "Walking Lunge", "Step-Up (Box)", "Cyclist Squat", "Poliquin Step-Up", "Goblet Squat", "Leg Extension", "Sissy Squat"],
    
    # 3: Hip Dominate
    "3": ["Deadlift", "Romanian Deadlift", "Barbell Hip Thrust", "Good Morning", "Zercher Good Morning", "Single Leg Good Morning", "Reverse Hyperextension", "Back Extension", "Supine Hip Extension", "Split Good Morning", "Single-Leg RDL", "Swiss Ball Glute-Ham", "Trap Bar Deadlift", "Lever RDL", "Staggered RDL (MD)", "Lever Deadlift", "Belt Squat Good Morning", "Glute-Ham Raise (GHD)", "DB RDL", "Lying Leg Curl", "Weighted Hypers", "KB Swing", "KB Single-Leg RDL", "KB Clean"],
    
    # 4: Horizontal Push
    "4": ["Bench Press", "Incline Bench Press", "DB Alt. Bench", "Close Grip Bench", "Reverse Grip Bench", "Dumbbell Bench", "DB Incline Bench", "One-Arm Bench", "One-Arm Incline Bench", "Flat / Incline Pushup", "Decline Pushups", "Dip / Weighted Dip", "HS Iso-Lat Chest", "HS Iso-Lat Incline", "Z-Press (Lever)", "Lever Chest Press", "Lever Incline Press", "Explosive Punch", "Weighted Pushup", "Incline DB Press", "Flat DB Press", "Parallette Pushup", "Decline Pushup (Box)", "KB Floor Press"],
    
    # 5: Horizontal Pull
    "5": ["Pendlay Row", "Bent-Over DB Row", "Bent-Over Row", "Standing Cable Row", "Face Pull", "2-Point DB Row Twist", "Modified T-Bar Row", "One-Arm Cable Row", "One-Arm Horiz. Pullup", "Iso-Lateral Row", "Iso-Lateral High Row", "Renegade Row (Lever)", "Rear Delt Fly (Lever)", "Meadows Row", "Supported Row (MD)", "DB Krome Row", "3-Point DB Row", "Chest Supported Row", "KB Gorilla Row", "KB Renegade Row"],
    
    # 6: Vertical Push
    "6": ["Shoulder Press", "Push Press", "Push Jerk", "Split Jerk", "DB Clean and Press", "DB Scaption", "DB One-Arm Press", "DB Alt Press", "Support DB 1-Arm Press", "Plate Raise + Truck", "DB Parallel Push Press", "HS Iso-Lat Shoulder", "Viking Press", "Z-Press (Lever)", "Thruster (Lever)", "Single-Arm Lever Press", "Seated DB Press", "Standing DB Press", "Arnold Press", "KB Overhead Press", "KB Bottoms-Up Press", "Handstand Pushup"],
    
    # 7: Vertical Pull
    "7": ["Pullup", "Chinup", "Mixed Grip Pullup", "Lat Pulldown", "Single-Arm Pull Down", "Single-Arm Pullup", "Side-to-Side Pullup", "Horizontal Pullup", "Iso-Lat Front Lat Pull", "Neutral Grip Lat Pull", "Weighted Pullup", "Vest Pullup", "Neutral Grip Pullup", "Weighted Chinup"],
    
    # 8: Rotational Core
    "8": ["Cable Push-Pull Rot.", "Cable Rotating Ext.", "Cable Rot. Crunch", "Cable Wood Chop", "Kneeling Wood Chop", "Seated Russian Twist", "Swiss Ball Wgt Roll", "Windshield Wiper", "Kneeling Rev. Chop", "Cable Reverse Chop", "Barbell Torque", "Alt Crunch & Press", "Rotational Jammer", "Landmine Rotation", "Sledgehammer Swing", "GHD Sit-Up", "Russian Twist", "Turkish Get-Up", "Slam Ball Rotation", "Around World Halo"],
    
    # 9: Static Core
    "9": ["Barbell Rollout", "Around World Plank", "Cable Core Press", "Side Plank w/ Row", "Rotational Cable Row", "Core Row", "Plank (2, 3, 4 Point)", "Dynamic Plank", "Plank Walkup", "Side Bridge (& Reach)", "T-Push and Hold", "3 / 4 Pt Supine Bridge", "Plank Rotations", "Pallof Press", "Weighted Plank (MD)", "Overhead Static Hold", "GHD Sorensen Hold", "Weighted Plank (Vest)", "L-Sit Hold", "Hollow Body Hold", "Plank on Slam Ball"],
    
    # 10: Conditioning
    "10": ["Dog Walk", "Rucking", "Jump Rope (Speed)", "Jump Rope (Double Unders)", "Heavy Bag (Freestyle)", "Heavy Bag (Power Rounds)", "Slam Ball Metcon", "KB Swings", "GHD Sit-Up (High Rep)", "Sled Drag"]
}
