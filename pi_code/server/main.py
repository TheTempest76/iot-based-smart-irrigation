import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sensor_tests"))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio
from datetime import datetime

from sensor_tests.hw209 import HW209
from sensor_tests.raindrop import RaindropSensor
from sensor_tests.dht11 import DHT11Sensor
from sensor_tests.sound import SoundSensor

app = FastAPI(title="Smart Irrigation API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

sensor_hub = None


@app.on_event("startup")
async def startup():
    global sensor_hub
    sensor_hub = SensorHub()


@app.on_event("shutdown")
async def shutdown():
    if sensor_hub:
        sensor_hub.cleanup()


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


@app.get("/")
async def root():
    return {"message": "Smart Irrigation API", "status": "running"}


@app.get("/api/sensors")
async def get_all_sensors():
    return sensor_hub.read_all()


@app.get("/api/sensors/soil")
async def get_soil_moisture():
    return {"soil_moisture": sensor_hub.soil_sensor.read_moisture()}


@app.get("/api/sensors/rain")
async def get_raindrop():
    return sensor_hub.raindrop_sensor.read_raindrop()


@app.get("/api/sensors/dht11")
async def get_dht11():
    return sensor_hub.dht11_sensor.read_dht()


@app.get("/api/sensors/sound")
async def get_sound():
    return sensor_hub.sound_sensor.read_decibels()


@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}
