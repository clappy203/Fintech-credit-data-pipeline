# 🏦 FinTech Credit Data Pipeline

## Overview

FinTech companies increasingly rely on **creditworthiness prediction models** to make fast, fair, and compliant lending decisions. While machine learning models often receive the spotlight, their effectiveness is fundamentally constrained by the **quality, reliability, and reproducibility of the underlying data pipelines**.

This project demonstrates a **production-ready, containerized data engineering solution** designed to reliably prepare structured training and testing datasets for credit risk modeling. It is built to run consistently across developer machines, client environments, and cloud platforms using Docker.

---

## Business Problem

Early-stage FinTech teams and consulting clients frequently face challenges such as:

- Manual or brittle data ingestion processes
- Inconsistent datasets across development and deployment environments
- Difficulty proving end-to-end reproducibility to auditors and regulators
- Slow or error-prone infrastructure setup on new client machines

For a boutique consulting firm, credibility depends not only on building accurate models, but on proving that **data systems are portable, deterministic, and production-ready**.

**Core question addressed by this project:**

> How can we design a fully automated, portable, and reproducible data ingestion pipeline that prepares clean training and testing datasets for credit risk modeling—without manual setup or environment-specific assumptions?

---

## Solution Overview

This project implements a **containerized ETL pipeline** that programmatically:

- Downloads credit risk datasets from Kaggle using authenticated API access
- Persists raw CSV data locally in a controlled, versionable format
- Dynamically creates PostgreSQL tables for training and testing datasets
- Loads data into the database using ORM-based schema management
- Executes identically using a single command on any machine with Docker

The system leverages **Docker, PostgreSQL, SQLAlchemy, and Poetry** to eliminate environment inconsistencies and ensure repeatable execution.

---

## Business Value

From both engineering and client perspectives, this solution:

- Accelerates onboarding by removing manual database and dependency setup
- Improves trust and auditability through deterministic, reproducible pipelines
- Enables parallel workflows by separating data engineering from modeling
- Demonstrates infrastructure maturity critical for FinTech engagements
- Serves as a portable demo artifact runnable live on client machines

---

## Project Features

- Fully automated data ingestion from external sources
- Dynamic database provisioning and table creation
- Modular Python architecture
- Dependency management with Poetry
- End-to-end containerization with Docker
- Designed for future ML and LLM system integration

---

## Project Structure

```graphql
fintechproject/
│
├── app/
│   └── my_project/
│       ├── __init__.py              # Python package marker
│       ├── main.py                  # ETL entry point
│       ├── kaggle_data.py           # Kaggle dataset download logic
│       ├── database_manager.py      # DB table creation & data loading
│
├── downloaded_dataset/              # Auto-created directory for CSV files
│
├── pyproject.toml                   # Poetry dependency configuration
├── Dockerfile                       # Docker image definition
├── .env                             # Environment variables
├── .dockerignore                    # Docker build exclusions
└── README.md                        # Project documentation
```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/TuringCollegeSubmissions/clomaku-DE2v2.3.5.git
cd clomaku-DE2v2.3.5
```

### 2. Configure Environment Variables

Create a `.env` file:

```bash
# Database credentials
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=fintech

# Kaggle credentials
KAGGLE_USERNAME=your_kaggle_username
KAGGLE_KEY=your_kaggle_api_key
```

**NOTE:** Kaggle credentials can be generated from your Kaggle account under Account → API.

---

## **Running the Pipeline**

### Using Docker (Recommended)

**Build the Docker Image**

```bash
docker build -t fintechproject .
```

**Run the Container**

```bash
docker run --env-file .env fintechproject
```

**This will:**

- Download the Kaggle dataset

- Save CSV files locally

- Create the PostgreSQL database and tables

- Populate train and test tables

---

### Running Locally (Without Docker)

**Ensure PostgreSQL is running locally, then:**

```graphql
pip install poetry
poetry install
poetry run python app/my_project/main.py
```

---

## Dependency Management

This project uses Poetry for dependency and environment management.

```bash
pip install poetry
poetry install
```

---

## Docker Hub

You can pull the published image:

```bash
docker pull your-dockerhub-username/fintechproject
```

To tag and push your own build:

```bash
docker tag fintechproject your-dockerhub-username/fintechproject
docker push your-dockerhub-username/fintechproject
```

---

```bash
docker tag fintechproject your-dockerhub-username/fintechproject
docker push your-dockerhub-username/fintechproject
```

---

## Dependencies & Libraries

This project is built using a modern Python backend stack focused on **data ingestion, environment management, and relational persistence**.  
All dependencies are production-proven and widely adopted in FinTech and data engineering ecosystems.

---

### Core Language

[![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)](https://www.python.org/)

---

### Data Processing

[![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)

- Used for reading, validating, and preparing CSV datasets before database insertion.

---

### Database & ORM

[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-RDBMS-336791?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red?logo=python&logoColor=white)](https://www.sqlalchemy.org/)

- **PostgreSQL** provides transactional integrity and reliability for structured credit data.
- **SQLAlchemy** is used for dynamic schema creation, ORM-based inserts, and database inspection.

---

### Environment & Configuration Management

[![python-dotenv](https://img.shields.io/badge/python--dotenv-Environment%20Variables-green)](https://pypi.org/project/python-dotenv/)

- Loads sensitive configuration (database credentials, Kaggle API keys) securely from `.env` files.

---

### External Data Access

[![Kaggle](https://img.shields.io/badge/Kaggle-API-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/docs/api)

- Authenticated access to Kaggle datasets using the official Kaggle API client.

---

### Containerization & Packaging

[![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Poetry](https://img.shields.io/badge/Poetry-Dependency%20Management-60A5FA?logo=python&logoColor=white)](https://python-poetry.org/)

- **Docker** ensures consistent execution across all environments.
- **Poetry** manages dependencies, virtual environments, and lockfiles.

---

## License

This project is licensed under the MIT License.
