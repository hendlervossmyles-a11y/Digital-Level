Level code.txt
import time
import math
from adafruit_circuitplayground import cp


OFF = (0, 0, 0)

BLUE = (0, 0, 255)
GREEN = (0, 128, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
WHITE = (0,0,0)


def roll_light(x):
    if x == 4:
        cp.pixels[0] = GREEN
        cp.pixels[4] = GREEN
        cp.pixels[5] = GREEN
        cp.pixels[9] = GREEN

    elif x == 5:
        cp.pixels[0] = YELLOW
        cp.pixels[4] = YELLOW
        cp.pixels[5] = YELLOW
        cp.pixels[9] = YELLOW
    elif x == 8:
        cp.pixels[0] = RED
        cp.pixels[4] = RED
        cp.pixels[5] = RED
        cp.pixels[9] = RED


def pitch_light(x):
    if x == 4:
        cp.pixels[1] = GREEN
        cp.pixels[3] = GREEN
        cp.pixels[6] = GREEN
        cp.pixels[8] = GREEN
    elif x == 5:
        cp.pixels[1] = YELLOW
        cp.pixels[3] = YELLOW
        cp.pixels[6] = YELLOW
        cp.pixels[8] = YELLOW
    elif x == 8:
        cp.pixels[1] = RED
        cp.pixels[3] = RED
        cp.pixels[6] = RED
        cp.pixels[8] = RED
roll_offset = 0
pitch_offset = 0

while True:
    # 1. Check for Tare / Calibration Button Press
    if cp.button_a:
        x, y, z = cp.acceleration
        # Set the current angles as the new offsets
        roll_offset = round(math.atan2(y, z) * (180 / math.pi))
        pitch_offset = round(math.atan2(x, z) * (180 / math.pi))

        # Provide visual feedback that calibration occurred
        cp.pixels.fill(WHITE)
        time.sleep(0.3)
        cp.pixels.fill(OFF)
        print("Calibrated! New Zero Offset - Roll:", roll_offset, "Pitch:", pitch_offset)
        time.sleep(0.5) # Small delay to prevent double-pressing

    # 2. Normal Operation: Read Acceleration
    x, y, z = cp.acceleration

    # Calculate raw angles
    raw_roll = round(math.atan2(y, z) * (180 / math.pi))
    raw_pitch = round(math.atan2(x, z) * (180 / math.pi))

    # 3. Apply the offset to get the adjusted angle
    roll = raw_roll - roll_offset
    pitch = raw_pitch - pitch_offset

    print("Adjusted Roll: {:.0f}°, Adjusted Pitch: {:.0f}°".format(roll, pitch))

    if -.05<roll <0 or 0<roll<.05:
        cp.pixels[1] = WHITE
        cp.pixels[3] = WHITE
        cp.pixels[6] = WHITE
        cp.pixels[8] = WHITE
    elif -4 <= roll <= 4:
        roll_light(4)
    elif 5 <= roll <= 8 or -5 >= roll >= -8:
        roll_light(5)
    else:
        roll_light(8)
    if -4 <= pitch <= 4:
        pitch_light(4)
    elif 5 <= pitch <= 8 or -5 >= pitch >= -8:
        pitch_light(5)
    else:
        pitch_light(8)
    time.sleep(1)