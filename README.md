# OrderFlow Analytics API

## 📊 Overview

This repository contains the backend service for the OrderFlow project's analytics layer. It is a high-performance, serverless API built with **FastAPI** designed to serve critical business intelligence (BI) metrics from a dedicated Data Warehouse (Star Schema).

The primary function of this service is to decouple the real-time operational database (OLTP) from the read-heavy analytics database (OLAP), ensuring that complex reporting queries do not affect the performance of the core OrderFlow chatbot application.

## 🚀 Architecture and Data Flow

The solution follows a modern, distributed architecture combining data ingestion and service delivery:

1.  **Source Database (OLTP):** OrderFlow's core PostgreSQL database (Supabase A) holds real-time sales, client, and product data.
2.  **ETL Pipeline (Python/GCP):** A scheduled Python script (deployed via Google Cloud Functions and triggered by Cloud Scheduler at 00:00 AM daily) migrates validated sales data from the Source DB to the Target DB.
3.  **Target Database (OLAP/Star Schema):** A separate PostgreSQL instance (Supabase B) optimized for reporting. Data is transformed into **Fact Sales** and **Dimension** tables.
4.  **Analytics API (FastAPI/Cloud Run):** This service reads the transformed data from Supabase B and exposes endpoints for consumption by the Frontend Dashboard.

| Component | Technology | Role |
| :--- | :--- | :--- |
| Core Service | FastAPI | High-speed JSON delivery for BI data |
| Deployment | Google Cloud Run | Serverless container hosting, scales to zero |
| ORM | SQLAlchemy | Database connection and data mapping |
| Data | PostgreSQL/Supabase B | Dedicated Star Schema Data Warehouse |

## 🛠️ Local Development Setup

### Prerequisites

* Python 3.10+
* `pip`
* PostgreSQL running (or access to your Supabase credentials)

### Steps

1.  **Clone the Repository:**
    ```bash
    git clone [your-repo-url]
    cd orderflow-api
    ```

2.  **Create and Activate Virtual Environment:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate  # or .venv\Scripts\activate.bat on Windows
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set Environment Variables:**
    The service requires the database connection string for your **Supabase B (Analytics)** project.
    
    ```bash
    export DATABASE_URL="postgresql://postgres:[YOUR_PASSWORD]@[YOUR_HOST]:5432/postgres"
    ```
    *(Note: Replace the bracketed values with your actual credentials).*

5.  **Run the API Locally:**
    The application uses Uvicorn as an ASGI server.
    ```bash
    uvicorn main:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`. You can access the documentation at `http://127.0.0.1:8000/docs`.

## ☁️ Deployment on Google Cloud Run

The deployment uses a `Dockerfile` for containerization, ensuring a consistent environment across development and production.

### Requirements

* Google Cloud SDK installed and configured.
* The `gcloud` CLI logged in and authenticated.
* Billing enabled on your GCP project.

### Deployment Commands

1.  **Build and Tag the Docker Image:**
    ```bash
    gcloud builds submit --tag gcr.io/[YOUR-PROJECT-ID]/orderflow-api
    ```

2.  **Deploy the Service to Cloud Run:**
    Remember to set the `DATABASE_URL` environment variable during deployment, pointing to your **Supabase B** instance.
    ```bash
    gcloud run deploy orderflow-api \
      --image gcr.io/[YOUR-PROJECT-ID]/orderflow-api \
      --platform managed \
      --region us-central1 \
      --allow-unauthenticated \
      --set-env-vars DATABASE_URL="[YOUR-ANALYTICS-DB-CONNECTION-STRING]"
    ```
    
The resulting URL will be the endpoint for your metrics dashboard.