# Pulse-Check-API ("Watchdog" Sentinel)

A Dead Man’s Switch backend API that monitors remote devices by tracking periodic heartbeats and triggering alerts when devices go offline.

---

## 🚀 Overview

This service allows devices to:

-  Register themselves with a timeout (eg. 60 seconds)
-  Send periodic heartbeats to stay "alive"
-  Automatically trigger alerts (logs) if they stop communicating

---

## 🧠 Architecture Diagram (Sequence Diagram)

![Pulse-Check-API Architecture Diagram](./public/arch-diagram.png)

---

## ⚙️ Tech Stack

-  Python (FastAPI)
-  SQLAlchemy & Pydantic
-  SQLite (default)

---

## 🛠️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/furahaderick/amalitech-dead-man-switch-api.git
cd amalitech-dead-man-switch-api
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup Environment

Create a `.env` file:

```env
DATABASE_URL="sqlite:///./pulsecheck.db"
```

### 4. Start Server

```bash
uvicorn main:app
```

Server will run on:

```bash
http://localhost:8000
```

---

## 📡 API Documentation

---

### 1. Register Monitor

**POST /monitors**

Creates a new monitor and starts (immediately) its timer.

#### Request Body

```json
{
	"id": "DEVICE-123",
	"timeout": 60,
	"alert_email": "furahaderick@amalitech.com"
}
```

#### Response

```json
{
  "message": "Monitor created",
  "monitor": { ... }
}
```

---

### 2. Send Heartbeat

**POST /monitors/{id}/heartbeat**

Resets the timer to prevent alert.

#### Response

```json
{
	"message": "Heartbeat received"
}
```

#### Errors

-  `404 Not Found` → Monitor does not exist

---

### 3. Pause Monitor

**POST /monitors/{id}/pause**

Stops the timer and prevents alerts.

#### Response

```json
{
	"message": "Monitor paused"
}
```

---

### 4. Get Monitor Status (Developer’s Choice)

**GET /monitors/{id}**

Returns the current state of a monitor.

#### Response

```json
{
	"id": "device-123",
	"status": "ACTIVE",
	"timeout": 60,
	"lastHeartbeatAt": "2026-04-27T10:00:00Z"
}
```

---

## 🔄 Monitor States

-  **ACTIVE** → Timer running, awaiting heartbeat
-  **PAUSED** → Timer stopped, no alerts triggered
-  **DOWN** → Timer expired, alert triggered

---

## 🚨 Alert Mechanism

When a monitor fails to send a heartbeat within the specified timeout:

-  The system logs:

```json
{
	"ALERT": "DEVICE DEVICE-123 IS DOWN!",
	"TIME": "<timestamp>"
}
```

-  Monitor status is updated to `DOWN`

---

## 💡 Developer’s Choice Feature

### Feature: Monitor Status Endpoint

Added:

```bash
GET /monitors/{id}
```

### Why?

-  Provides visibility into device state
-  Useful for debugging and monitoring dashboards
-  Improves usability of the API (in case of very many devices)

---

## ⚠️ Limitations

-  Timers are stored in-memory and will reset if the server restarts
-  Not suitable for distributed systems in current form

### Production Improvements

-  Use Redis or a job queue (e.g., BullMQ)
-  Persist timer state externally
-  Add retry logic for alerts
-  Implement authentication

---

## 🧪 Manual Testing Scenarios

1. Create a monitor with short timeout (e.g., 10s)
2. Do nothing → alert should trigger
3. Send heartbeat periodically → no alert
4. Pause monitor → no alert even after timeout
5. Resume via heartbeat → timer restarts

---

## 📦 Project Structure

```bash
(project-root)/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   └── timer_manager.py
│   ├── models/
│   │   └── monitor.py
│   ├── routes/
│   │   └── monitors.py
│   ├── schemas/
│   │   └── monitor.py
│   └── services/
│       ├── alert_service.py
│       └── monitor_service.py
└── main.py
```

---

## ✅ Submission Checklist

-  Public repository
-  Clean commit history
-  Working server (`uvicorn main:app`)
-  Architecture diagram included
-  API documentation complete

---

## 👨‍💻 Author

`@furahaderick` Furaha Yves Derick Dukundane
