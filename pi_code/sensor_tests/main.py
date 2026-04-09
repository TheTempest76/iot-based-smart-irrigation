import RPi.GPIO as GPIO
import time
from datetime import datetime

from hw209 import HW209
from raindrop import RaindropSensor
from dht11 import DHT11Sensor
from sound import SoundSensor


class SensorHub:
    def __init__(self):
        self.soil_sensor = HW209(pin=17)
        self.raindrop_sensor = RaindropSensor(pin=27)
        self.dht11_sensor = DHT11Sensor(pin=4)
        self.sound_sensor = SoundSensor(channel=0)

    def read_all(self):
        return {
            "timestamp": datetime.now().isoformat(),
            "soil_moisture": self.soil_sensor.read_moisture(),
            "raindrop": self.raindrop_sensor.read_raindrop(),
            "dht11": self.dht11_sensor.read_dht(),
            "sound": self.sound_sensor.read_decibels(),
        }

    def cleanup(self):
        self.soil_sensor.cleanup()
        self.raindrop_sensor.cleanup()


if __name__ == "__main__":
    hub = SensorHub()
    try:
        while True:
            data = hub.read_all()
            print(data)
            time.sleep(5)
    except KeyboardInterrupt:
        hub.cleanup()
