import random
import time
from bot import send


COOLDOWN = 30  # seconds for testing; later 3 * 60 * 60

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
    last_sent = 0
    for _ in range(15):
        message = complain(moisture)
        ready = time.time() - last_sent >= COOLDOWN
        if message != last_message and ready:
            print(f"[{moisture:3}%] {message}")
            send(f"{message}\nSoil moisture: {moisture}%")
            last_message = message
            last_sent = time.time()

        moisture -= random.randint(3, 10)  # the soil dries out
        
        if moisture < 15:
            moisture = 90                  # someone waters it
            send("--watering--")
            send(f"Thank you, human! Moisture is now {moisture}%")
        time.sleep(5)

if __name__ == "__main__":
    main()