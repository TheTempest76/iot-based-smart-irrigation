import RPi.GPIO as GPIO
import time


class RaindropSensor:
    def __init__(self, pin=27):
        self.pin = pin
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

    def read_raindrop(self):
        try:
            value = GPIO.input(self.pin)
            return {
                " raining": value == GPIO.LOW,
                "value": 0 if value == GPIO.LOW else 100,
            }
        except Exception as e:
            return {"error": str(e)}

    def cleanup(self):
        GPIO.cleanup(self.pin)


if __name__ == "__main__":
    sensor = RaindropSensor()
    try:
        while True:
            data = sensor.read_raindrop()
            print(f"Raindrop: {data}")
            time.sleep(2)
    except KeyboardInterrupt:
        sensor.cleanup()
