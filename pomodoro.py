import time
import os
def pomodoro ():
    sec = 0
    min = 0
    while True:
        print(f"{min}:{sec}")
        sec += 1
        if sec == 60:
            sec = 0
            min += 1
        if min == 25:
            print("Time to take a break!")
            time.sleep(300)
        time.sleep(1)
        os.system("clear")
pomodoro()
