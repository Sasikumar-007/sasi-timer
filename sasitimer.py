import time
import winsound  

def countdown_timer(seconds):
    while seconds:
        mins, secs = divmod(seconds, 60)
        timer = f"{mins:02}:{secs:02}"
        print(timer, end="\r")
        time.sleep(1)
        seconds -= 1
    
    print("⏰ Time's up!")
    winsound.Beep(1000, 1000)  

if __name__ == "__main__":
    user_time = int(input("Enter time in seconds: "))
    countdown_timer(user_time)
