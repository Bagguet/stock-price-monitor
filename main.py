import time 
from info import main_program
from datetime import datetime, timedelta

def get_seconds_until_2200():
    now = datetime.now()
    target = now.replace(hour=22, minute=0, second=0, microsecond=0)
    if now >= target:
        target += timedelta(days=1)
        
    seconds_left = (target - now).total_seconds()
    return seconds_left 

while True:
    seconds = get_seconds_until_2200()
    print(f"Sleep for {seconds/3600:.2f} hours")
    time.sleep(seconds)
    
    main_program()
    
    time.sleep(60)