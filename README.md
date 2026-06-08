# MLOps Technical Assessment

## Overview

This project processes a CSV dataset containing market price data, computes a rolling mean over the `close` column, generates trading signals, and outputs summary metrics in JSON format.

The pipeline includes:

* Configuration management using YAML
* Input validation
* Rolling mean calculation
* Signal generation
* Metrics reporting
* Logging
* Docker support
* Error handling

---

## Project Structure

```text
.
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── README.md
├── metrics.json
└── run.log
```

---

## Local Run Instructions

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## Docker Build

Build the Docker image:

```bash
docker build -t mlops-task .
```

---

## Docker Run

Run the container:

```bash
docker run --rm mlops-task
```

---

## Configuration

Example `config.yaml`:

```yaml
seed: 42
window: 5
version: "v1"
```

---

## Example metrics.json

```json
{
  "version": "v1",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.4989,
  "latency_ms": 55,
  "seed": 42,
  "status": "success"
}
```

---

## Error Handling

The application writes a metrics JSON file in both success and failure cases.

Example error output:

```json
{
  "version": "v1",
  "status": "error",
  "error_message": "Input file not found: missing.csv"
}
```

---

## Logging

Execution logs are written to `run.log`.

Example log entries:

```text
INFO - Job started
INFO - Config validated
INFO - Rows loaded
INFO - Rolling mean computed
INFO - Signal generation completed
INFO - Job completed successfully
```
