# PulseOps — Real-Time Anomaly Detection & Root-Cause Ranking Copilot

An end-to-end **AIOps** observability platform for microservice telemetry, combining **rolling-median MAD + conformal prediction** anomaly detection, **graph-propagation Root Cause Analysis (RCA)**, **Evidently** data drift reporting, **FastAPI**, and **Streamlit**.

---

## Key Capabilities

- **Statistically Calibrated Anomaly Detection:** Detects point and contextual spikes in time-series metrics using rolling-median Median Absolute Deviation (MAD) and conformal prediction intervals.
- **Graph-Based Root Cause Ranking:** Propagates anomaly scores across a microservice dependency graph (`NetworkX`) to rank likely upstream root causes.
- **Automated Drift Monitoring:** Generates **Evidently** data and target drift reports to catch distribution shifts before alerts degrade.
- **Full Observability Stack:** Includes FastAPI endpoints, interactive Streamlit + Plotly + PyVis dashboards, Prometheus metrics, and Grafana provisioning.

---

## How It Works

```
Telemetry Stream / NAB Dataset
        │
        ├──▶ Rolling-Median MAD + Conformal Detector ──▶ Anomaly Events
        │                                                       │
        └──▶ Service Dependency Graph (NetworkX) ───────────────┴──▶ Graph-Propagation RCA Ranking
```

1. **Detection (`app/`):** Streams or ingests metric series (including NAB benchmark datasets in `nab_dataset/`), computing dynamic conformal bounds.
2. **Root-Cause Analysis:** Correlates simultaneous anomalies along service edges to surface the highest-probability root-cause service.
3. **Visualization & Drift:** Displays live anomaly timelines, interactive dependency graphs, and Evidently drift reports in Streamlit.

---

## Project Structure

```text
04_aiops_anomaly_rca_copilot/
├── app/                   # FastAPI backend, anomaly detectors, RCA engine & Streamlit UI
├── configs/               # Service topology & detector configurations
├── grafana/               # Grafana dashboard & datasource provisioning
├── nab_dataset/           # Numenta Anomaly Benchmark time-series data
├── scripts/               # Data seeding & evaluation scripts
├── tests/                 # Pytest unit & integration tests
├── docker-compose.yml     # Multi-container stack (API, Streamlit, Postgres, Grafana)
├── Makefile               # Common dev, lint, and test targets
└── pyproject.toml         # Project dependencies & tooling config
```

---

## Quickstart

### Option A: Local Python (`uv`)

```bash
uv venv --python 3.12
uv pip install -e ".[dev]"
```

Run the API and Streamlit dashboard:
```bash
uvicorn app.main:app --reload --port 8000
streamlit run app/dashboard.py --server.port 8501
```

### Option B: Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

Run tests:
```bash
pytest
```

---

## Tech Stack

- **Analytics & ML:** NumPy, Pandas, Statsmodels, NetworkX, Evidently
- **Backend & UI:** FastAPI, Uvicorn, Pydantic, Streamlit, Plotly, PyVis, Prometheus Client
- **Infrastructure:** PostgreSQL, SQLAlchemy, Docker Compose, Grafana

---

## Author

- **Ayush Rathi** (M.Sc. Data Science, Manipal Academy of Higher Education)
- **GitHub:** [@Ayush-Rathi85](https://github.com/Ayush-Rathi85) · **LinkedIn:** [ayush-rathi04](https://www.linkedin.com/in/ayush-rathi04) · **Kaggle:** [ayushrathi47](https://www.kaggle.com/ayushrathi47)
