from playsound import playsound
import os
import time

audio_path=os.path.abspath("mixkit-short-rooster-crowing-2470.wav")



CLEAR="\033[2J"
CLEAR_AND_RETURN="\033[H"

print(CLEAR)
def alarm(seconds):
    time_elapsed=0

    while time_elapsed<seconds:
        time.sleep(1)

        time_elapsed+=1
        time_left=seconds-time_elapsed

        #hours_left=time_left//3600
        mins_left=time_left//60
        seconds_left=time_left % 60

        print(f"{CLEAR_AND_RETURN}Alarm will Sound in: {mins_left:02d}:{seconds_left:02d}")
    playsound(audio_path)

minutes=int(input("How many minutes to wait: "))
seconds=int(input("How many seconds to wait: "))
total_seconds=minutes*60+seconds

alarm(total_seconds)