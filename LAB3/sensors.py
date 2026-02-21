# sensors.py

import random

def get_sensor_event():
    disasters = ["FIRE", "FLOOD", "EARTHQUAKE", "NO_DISASTER"]
    disaster = random.choice(disasters)

    if disaster == "NO_DISASTER":
        severity = 0
    else:
        severity = random.randint(1, 5)

    return disaster, severity
