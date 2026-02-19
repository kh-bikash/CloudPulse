# Autonomous Cloud Cost Optimizer (CloudPulse)

An enterprise-grade, autonomous system for analyzing cloud usage (AWS/Azure), detecting waste, and predicting future costs. Built with Python (FastAPI), Vanilla JS, and Docker.

## Features

- **Multi-Cloud Support**: AWS, Azure, and Mock (Simulated) modes.
- **Cost Analysis**: Tracks daily changes in cloud spend.
- **Resource Scanning**: Auto-discovers EC2/VMs, RDS, and unattached volumes.
- **Optimization Engine**: Recommends stopping idle instances (CPU < 1%) and deleting unattached storage.
- **Prediction Engine**: Uses Linear Regression to forecast next month's bill.
- **Background Jobs**: Celery workers for periodic scanning and billing sync.
- **Enterprise UI**: Clean, responsive dashboard with dark mode support.

## Tech Stack

- **Backend**: Python 3.11, FastAPI, SQLAlchemy, Alembic, Celery.
- **Frontend**: HTML5, CSS3 (Enterprise Theme), Vanilla JS, Chart.js.
- **Database**: PostgreSQL 15.
- **Queue/Cache**: Redis 7.
- **Infrastructure**: Docker Compose.

## Getting Started

### Prerequisites

- Docker Desktop installed and running.

### Installation

1.  **Clone the repository** (if applicable).
2.  **Navigate to the project root**:
    ```bash
    cd d:\Projects\CloudPulse
    ```
3.  **Start the application**:
    ```bash
    docker compose up --build -d
    ```

### Accessing the App

- **Frontend Dashboard**: [http://localhost:3001](http://localhost:3001)
- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)

### Verification Steps

1.  **Register**: Go to localhost:3001 and create a new account.
2.  **Connect Cloud**: Go to "Settings" and add a "Mock" provider account (Name: "Demo Cloud", Provider: "Mock").
3.  **Sync Data**: Click "Sync Data" on the Dashboard.
4.  **View Insights**:
    - **Dashboard**: See cost trends and predictions.
    - **Resources**: View the list of mock resources.
    - **Optimization**: Check for "Idle Instance" recommendations.

## Directory Structure

- `backend/`: FastAPI application and Celery worker.
- `frontend/`: Nginx-served Vanilla JS application.
- `docker/`: Config files.

## License

Internal Enterprise License.
