import RPi.GPIO as GPIO
import time
import adc0834


class SoundSensor:
    def __init__(self, channel=0):
        self.channel = channel
        adc0834.setup()

    def read_sound_level(self):
        try:
            value = adc0834.get_result(self.channel)
            return {
                "raw_value": value,
                "level": "quiet"
                if value < 50
                else "moderate"
                if value < 150
                else "loud",
            }
        except Exception as e:
            return {"error": str(e)}

    def read_decibels(self):
        data = self.read_sound_level()
        if "error" in data:
            return data
        raw = data.get("raw_value", 0)
        db = round((raw / 255) * 100, 1)
        return {"decibels": db, "level": data.get("level")}


if __name__ == "__main__":
    sensor = SoundSensor()
    try:
        while True:
            data = sensor.read_decibels()
            print(f"Sound Level: {data}")
            time.sleep(1)
    except KeyboardInterrupt:
        pass
