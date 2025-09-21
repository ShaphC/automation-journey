from datetime import datetime
import os

def log_message():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = f"[{now}] Automation says hello!"
    
    # Make a logs folder if it doesn’t exist
    os.makedirs("logs", exist_ok=True)
    
    with open("logs/automation_log.txt", "a") as f:
        f.write(message + "\n")
    
    print(message)

if __name__ == "__main__":
    log_message()
