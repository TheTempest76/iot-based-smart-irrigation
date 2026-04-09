# 🌱 Smart Irrigation System (IoT + Automation)

A plug-and-play IoT-based smart irrigation system using **Raspberry Pi**, **Python backend**, and a **Next.js dashboard** for monitoring and control.

---

## 🚀 Features

* 📡 Real-time sensor data collection (soil moisture, temperature, humidity, light, sound)
* 🔁 Periodic data streaming (every 10 seconds)
* 💾 CSV-based data logging with timestamps
* 🤖 Automatic irrigation based on sensor thresholds
* 🎛️ Manual + Auto control via web UI
* ⚡ Pump control using relay module

---

## 🧱 Architecture

```
Raspberry Pi (Sensors + Pump)
        ↓
  HTTP (POST)
        ↓
Laptop Server (Flask/FastAPI)
        ↓
   CSV Storage + Logic
        ↓
 Control Commands → Raspberry Pi
        ↓
     Next.js UI (Dashboard)
```

---

## 🛠️ Tech Stack

* **Raspberry Pi** – Sensor data collection + actuator control
* **Python (Flask/FastAPI)** – Backend server
* **Next.js** – Frontend dashboard
* **CSV** – Data storage (for simplicity)

---

## 📦 Setup

### 1. Raspberry Pi

* Connect sensors + relay module
* Run sensor script to:

  * Read data
  * Send to server every 10s
* Run pump control server
* Enable auto-start on boot

---

### 2. Backend (Laptop)

* Start Python server:

  * Receives sensor data (`/data`)
  * Stores in CSV
  * Runs irrigation logic
* Sends pump control commands (`/pump`)

---

### 3. Frontend (Next.js)

* Dashboard to:

  * View live sensor data
  * Toggle **Auto / Manual mode**
  * Control pump manually

---

## 🔄 Workflow

1. Sensors collect data on Raspberry Pi
2. Data sent to backend every 10 seconds
3. Backend logs data + evaluates conditions
4. Pump triggered automatically or via UI
5. UI displays system status in real-time

---

## 📌 Future Improvements

* 📊 Data visualization (charts)
* 🧠 ML-based irrigation prediction
* ☁️ Cloud deployment
* 🔗 LangChain-based scheduling (fertilizer/pesticides)

---

## ⚠️ Notes

* Ensure both devices are on the same network
* Use static IP or hostname for communication
* Configure firewall to allow required ports

