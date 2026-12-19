# servo.py: a hobby servo on a PWM pin.
# The servo wants a pulse every 20 ms (50 Hz); the pulse's width picks the
# angle: 0.5 ms is 0 degrees and 2.5 ms is 180 degrees.
from machine import Pin, PWM

class Servo:
    def __init__(self, pin):
        self.pwm = PWM(Pin(pin))
        self.pwm.freq(50)

    def angle(self, degrees):
        degrees = max(0, min(180, degrees))
        self.pwm.duty_ns(500_000 + int(degrees * 2_000_000 / 180))
