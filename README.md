# 🚀 CloudPulse  
## Autonomous Cloud Cost Optimizer

<p align="center">
  <img src="https://img.shields.io/badge/Enterprise-Grade-black?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Multi--Cloud-AWS%20%7C%20Azure-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Dockerized-Full%20Stack-blueviolet?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Production%20Ready-success?style=for-the-badge" />
</p>

<p align="center">
  <b>Enterprise-grade autonomous cloud cost optimization platform</b><br>
  Detect waste • Predict spend • Auto-optimize resources • Multi-cloud ready
</p>

---

## 🧠 Overview

CloudPulse is a production-ready FinOps automation platform that monitors cloud usage across AWS and Azure, detects cost inefficiencies, predicts future spend, and provides intelligent optimization recommendations.

Designed to simulate internal tooling used at large enterprises and cloud-native organizations.

---

## ✨ Key Features

### ☁️ Multi-Cloud Support
- AWS Integration
- Azure Integration
- Mock Mode (for demo/testing)
- Multi-account architecture

---

### 💰 Cost Analysis Engine
- Daily spend tracking
- Historical billing storage
- Cost drift detection
- Usage analytics dashboard

---

### 🖥 Resource Discovery
Automatically scans and detects:
- EC2 / Azure VMs
- RDS / Databases
- Unattached volumes
- Idle compute resources
- Over-provisioned instances

---

### ⚙️ Optimization Engine
Generates intelligent recommendations:
- Stop idle instances (CPU < 1%)
- Resize over-provisioned VMs
- Delete unattached storage
- Reduce unnecessary compute costs

---

### 📈 Prediction Engine
Machine learning powered:
- Next month bill forecast
- Cost growth projection
- Trend visualization
- Anomaly detection

Powered by:
- Pandas
- NumPy
- Scikit-learn (Linear Regression)

---

### 🔁 Background Processing
Celery workers handle:
- Periodic resource scanning
- Billing sync jobs
- Optimization calculations
- Prediction updates

---

### 🖥 Enterprise Dashboard
- Clean responsive UI
- Dark mode
- Cost graphs
- Optimization alerts
- Resource visibility
- Real-time sync actions

Built with:
- Vanilla JavaScript
- Chart.js
- HTML5 / CSS3
- Nginx

---

## 🏗 Tech Stack

### Backend
- FastAPI
- SQLAlchemy (Async)
- Celery
- Alembic
- Python 3.11

### Frontend
- Vanilla JS
- HTML5
- CSS3
- Chart.js

### Infrastructure
- Docker Compose
- PostgreSQL 15
- Redis 7
- Nginx

---

## 🐳 Architecture

Frontend (Nginx)
↓
FastAPI Backend (Async)
↓
PostgreSQL Database
↓
Celery Workers
↓
Redis Queue


---

## ⚡ Getting Started

### Requirements
- Docker Desktop installed and running

---

### Run the Project

```bash
cd D:\Projects\CloudPulse
docker compose up --build -d

🌐 Access the Application

Frontend Dashboard:

http://localhost:3001


API Documentation:

http://localhost:8000/docs
```

🧪 Demo Walkthrough

Open the frontend dashboard.

Register a new account.

Navigate to Settings.

Add a cloud account:

Name: Demo Cloud

Provider: Mock

Return to Dashboard.

Click "Sync Data".

View:

Cost trends

Resource list

Optimization recommendations

Bill predictions

```

📁 Project Structure
CloudPulse/
├── backend/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── worker.py
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── js/
│   └── css/
│
├── docker-compose.yml
└── README.md
```

🎯 Why This Project Stands Out

CloudPulse demonstrates:

Distributed architecture

Async backend development

Background job processing

Multi-cloud integrations

Cost optimization algorithms

Machine learning forecasting

Containerized production setup

Real-world FinOps automation

This is not a basic CRUD application — it simulates enterprise-grade internal tooling.

🚀 Future Enhancements

Kubernetes deployment

Real AWS Cost Explorer ingestion

Slack / Email alerting

Auto-shutdown automation engine

Terraform integration

Multi-tenant SaaS mode

RBAC support

---
🪪 License

Internal Enterprise License
Portfolio & Demonstration Use Only

---

👨‍💻 Author

Bikash Kh
Enterprise Backend & Distributed Systems Developer
