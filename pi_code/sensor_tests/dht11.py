import Adafruit_DHT
import time


class DHT11Sensor:
    def __init__(self, pin=4):
        self.pin = pin
        self.sensor = Adafruit_DHT.DHT11

    def read_dht(self):
        try:
            humidity, temperature = Adafruit_DHT.read_retry(self.sensor, self.pin)
            if humidity is not None and temperature is not None:
                return {
                    "temperature": round(temperature, 1),
                    "humidity": round(humidity, 1),
                }
            return {"error": "Failed to read from DHT11 sensor"}
        except Exception as e:
            return {"error": str(e)}

    def read_temperature(self):
        data = self.read_dht()
        return data.get("temperature")

    def read_humidity(self):
        data = self.read_dht()
        return data.get("humidity")


if __name__ == "__main__":
    sensor = DHT11Sensor()
    try:
        while True:
            data = sensor.read_dht()
            print(
                f"Temperature: {data.get('temperature')}°C, Humidity: {data.get('humidity')}%"
            )
            time.sleep(2)
    except KeyboardInterrupt:
        pass
