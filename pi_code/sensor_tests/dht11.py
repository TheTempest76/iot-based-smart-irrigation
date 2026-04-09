import adafruit_dht
import board
import time


class DHT11Sensor:
    def __init__(self, pin=board.D4):  # GPIO4 (physical pin 7)
        self.dht = adafruit_dht.DHT11(pin, use_pulseio=False)

    def read_dht(self):
        try:
            temperature = self.dht.temperature
            humidity = self.dht.humidity

            if temperature is not None and humidity is not None:
                return {
                    "temperature": round(temperature, 1),
                    "humidity": round(humidity, 1),
                }

            return {"error": "Failed to read from DHT11 sensor"}

        except RuntimeError as e:
            # DHT sensors often throw transient errors
            return {"error": str(e)}

        except Exception as e:
            self.dht.exit()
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
                f"Temperature: {data.get('temperature')}°C, "
                f"Humidity: {data.get('humidity')}%"
            )
            time.sleep(2)

    except KeyboardInterrupt:
        print("Stopped")