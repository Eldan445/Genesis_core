from sentinel import monitor_target
from healer import GenesisHealer
from vault import request_permission

def run_genesis_loop(target_file):
    # Pulse Check: Let us know the script started
    print(f"\n--- 🛰️ GENESIS: Monitoring {target_file} ---")
    
    # 1. Run the target and check for crashes
    crash_data = monitor_target(target_file)
    
    if crash_data:
        print("🚩 Crash detected! Awakening the Healer...")
        healer = GenesisHealer()
        suggestion = healer.generate_fix(crash_data)
        
        # 2. Permission Gate
        if request_permission(crash_data['error_message'], suggestion):
            print("⚙️ Applying autonomous fix...")
            if healer.apply_fix(target_file, suggestion):
                print("✅ Healing Complete. System restored.")
        else:
            print("🚫 Fix declined. Keeping original code.")
    else:
        # If the code is already fixed, we need to know!
        print("🟢 STATUS: System Healthy. No healing required.")

# CRITICAL: This part tells Python to actually run the code
if __name__ == "__main__":
    run_genesis_loop("target_app.py")