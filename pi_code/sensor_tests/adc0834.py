import RPi.GPIO as GPIO
import time

CS = 5
CLK = 25
DI = 23
DO = 24


def setup():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(CS, GPIO.OUT)
    GPIO.setup(CLK, GPIO.OUT)
    GPIO.setup(DI, GPIO.OUT)
    GPIO.setup(DO, GPIO.IN)


def get_result(channel):
    if channel < 0 or channel > 3:
        return -1

    GPIO.output(CS, 0)
    GPIO.output(CLK, 0)

    command = channel
    command |= 0x18
    command <<= 3

    for i in range(5):
        if command & 0x80:
            GPIO.output(DI, 1)
        else:
            GPIO.output(DI, 0)
        command <<= 1
        GPIO.output(CLK, 1)
        GPIO.output(CLK, 0)

    result = 0
    for i in range(8):
        GPIO.output(CLK, 1)
        GPIO.output(CLK, 0)
        result <<= 1
        if GPIO.input(DO):
            result |= 0x01

    GPIO.output(CS, 1)
    return result