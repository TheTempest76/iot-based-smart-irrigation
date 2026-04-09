import RPi.GPIO as GPIO
import time


class HW209:
    def __init__(self, pin=17):
        self.pin = pin
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.IN)

    def read_moisture(self):
        try:
            value = GPIO.input(self.pin)
            return 0 if value == GPIO.LOW else 100
        except Exception as e:
            return {"error": str(e)}

    def cleanup(self):
        GPIO.cleanup(self.pin)


if __name__ == "__main__":
    sensor = HW209()
    try:
        while True:
            moisture = sensor.read_moisture()
            print(f"Soil Moisture: {moisture}%")
            time.sleep(2)
    except KeyboardInterrupt:
        sensor.cleanup()
