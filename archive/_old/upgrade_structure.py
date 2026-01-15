import os
import shutil

# The new architecture folders we need
folders_to_create = [
    "core",
    "modules/AIRmaker",
    "modules/dsa_tracker",
    "rust_engine/src"
]

# Files to move (Cleanup)
# We move your existing day1-10 scripts into the tracker module
files_to_move = {
    "modules/dsa_tracker": [f"day{i}.py" for i in range(1, 11)]  # day1.py to day10.py
}

def upgrade_lattice():
    print("🚧 Starting Lattice Architecture Upgrade...")
    
    # 1. Create the new folder structure
    for folder in folders_to_create:
        os.makedirs(folder, exist_ok=True)
        print(f"✅ Created Directory: {folder}")

    # 2. Move existing DSA files to their new home
    print("\n📦 Moving DSA scripts to /modules/dsa_tracker...")
    for dest, filenames in files_to_move.items():
        for filename in filenames:
            if os.path.exists(filename):
                shutil.move(filename, os.path.join(dest, filename))
                print(f"   -> Moved {filename}")
            else:
                print(f"   (Skipped {filename}, not found)")

    # 3. Create the new Brain files if they don't exist
    new_files = [
        "core/main.py",
        "core/database.py", # This will be the NEW system DB
        "modules/AIRmaker/logic.py"
    ]
    
    for f in new_files:
        if not os.path.exists(f):
            with open(f, 'w') as file:
                pass
            print(f"📄 Created new system file: {f}")

    print("\n🚀 Lattice Upgrade Complete! Your folder is now structured.")

if __name__ == "__main__":
    upgrade_lattice()