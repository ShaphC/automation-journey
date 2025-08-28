import os
from datetime import datetime

def greet_user():
    user = os.getlogin()
    hour = datetime.now().hour
    
    if hour < 12:
        msg = f"🌅 Good morning, {user}! Time to start fresh."
    elif hour < 18:
        msg = f"🌞 Good afternoon, {user}! Keep going strong."
    else:
        msg = f"🌙 Good evening, {user}! Time to wrap up."
    
    print(msg)

if __name__ == "__main__":
    greet_user()
