# Servo sweep: the servo on GP16 turns from 0 to 180 degrees and back, a
# degree every 15 ms. servo.py, in the next tab, turns an angle into the
# pulse width the servo reads.
import time
from servo import Servo

servo = Servo(16)

while True:
    for angle in range(0, 181):
        servo.angle(angle)
        time.sleep_ms(15)
    print("at 180")
    for angle in range(180, -1, -1):
        servo.angle(angle)
        time.sleep_ms(15)
    print("at 0")
