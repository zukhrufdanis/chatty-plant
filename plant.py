import random
import time
from bot import send, get_commands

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
    while True:
        message = complain(moisture)
        ready = time.time() - last_sent >= COOLDOWN
        if message != last_message and ready:
            print(f"[{moisture:3}%] {message}")
            send(f"{message}\nSoil moisture: {moisture}%")
            last_message = message
            last_sent = time.time()

        moisture -= random.randint(3, 10)  # the soil dries out

        if moisture < 15:
            moisture = 70                  # someone waters it
            send("--watering--")
            send(f"Thank you, human! Moisture is now {moisture}%")

        # wait 5 seconds while listening for /status
        next_reading = time.time() + 5
        while time.time() < next_reading:
            wait = max(1, int(next_reading - time.time()))
            if "/status" in get_commands(wait):
                send(f"{complain(moisture)}\nSoil moisture: {moisture}%")

if __name__ == "__main__":
    main()