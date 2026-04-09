# Smart Irrigation System (IoT)

A plug-and-play IoT-based smart irrigation system using **Raspberry Pi**, **Python/FastAPI backend**, and a **Next.js dashboard** for monitoring.

---

## Architecture

```
┌─────────────┐     HTTP/FastAPI      ┌─────────────────┐
│ Host Laptop │◄─────────────────────►│   Raspberry Pi  │
│   (Next.js) │   http://PI_IP:8000  │   (FastAPI)     │
│   :3000     │                       │                 │
└─────────────┘                       │ ┌─────────────┐ │
                                      │ │sensor_tests │ │
                                      │ │  - hw209    │ │
                                      │ │  - raindrop │ │
                                      │ │  - dht11    │ │
                                      │ │  - sound    │ │
                                      │ │  - main.py  │ │
                                      │ └─────────────┘ │
                                      └─────────────────┘
```

---

## Project Structure

```
pi_code/
├── sensor_tests/          # Sensor modules (runs on Pi)
│   ├── hw209.py           # Soil moisture sensor
│   ├── raindrop.py        # Rain detection sensor
│   ├── dht11.py           # Temperature/humidity sensor
│   ├── sound.py           # Sound level sensor
│   └── main.py            # Aggregates all sensor data
└── server/
    ├── main.py            # FastAPI server
    └── requirements.txt   # Python dependencies

ui/                        # Host laptop Next.js dashboard
├── src/
│   ├── app/               # Next.js app router
│   ├── components/        # React components
│   └── lib/               # API utilities
└── package.json
```

---

## Setup

### 1. Raspberry Pi

```bash
cd pi_code/server
pip install -r requirements.txt
python main.py
```

### 2. Host Laptop

```bash
cd ui
npm install
npm run dev
```

Update `ui/.env.local` with your Pi's IP:
```
PI_SERVER_URL=http://192.168.1.100:8000
```

---

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/sensors` | All sensor data |
| `GET /api/sensors/soil` | Soil moisture |
| `GET /api/sensors/rain` | Rain status |
| `GET /api/sensors/dht11` | Temperature/humidity |
| `GET /api/sensors/sound` | Sound level |
| `GET /api/health` | Health check |

---

## Hardware

| Sensor | GPIO/Pin |
|--------|----------|
| HW-209 (soil) | GPIO 17 |
| Raindrop | GPIO 27 |
| DHT11 | GPIO 4 |
| Sound (ADC) | Channel 0 |
