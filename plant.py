import random
import time
from bot import send


def complain(moisture):
    if moisture < 20:
        return "I AM DYING. Say goodbye to the pot next door for me."
    if moisture < 40:
        return "I'm thirsty. You forgot, didn't you?"
    if moisture > 80:
        return "Enough! I'm a plant, not a fish."
    return "I'm fine."


def main():
    moisture = 70
    last_message = None
    for _ in range(15):
        message = complain(moisture)
        
        if message != last_message:
            print(f"[{moisture:3}%] {message}")
            send(f"{message}\nSoil moisture: {moisture}%")
            
        last_message = message
        
        moisture -= random.randint(3, 10)  # the soil dries out
        
        if moisture < 15:
            moisture = 90                  # someone waters it
            send(f"Thank you, human! Moisture is now {moisture}%")
        time.sleep(1)

if __name__ == "__main__":
    main()