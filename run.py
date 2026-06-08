import argparse
import logging
import yaml
import pandas as pd
from pathlib import Path
import json
import time
import numpy as np
import sys


parser = argparse.ArgumentParser()

parser.add_argument("--input", required=True)
parser.add_argument("--config", required=True)
parser.add_argument("--output", required=True)
parser.add_argument("--log-file", required=True)

args = parser.parse_args()
logging.basicConfig(
    filename=args.log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )
try:    
    logging.info("Job started")
    start_time = time.time()
    with open(args.config, "r") as f:
        config = yaml.safe_load(f)

    required_fields = ["seed", "window", "version"]

    for field in required_fields:
        if field not in config:
            raise ValueError(f"Missing required config field: {field}")

    seed = config["seed"]
    window = config["window"]
    version = config["version"]
    np.random.seed(seed)
    logging.info(
        f"Config validated: seed={seed}, window={window}, version={version}"
    )


    if not Path(args.input).exists():
        raise FileNotFoundError(f"Input file not found: {args.input}")

    df = pd.read_csv(args.input)


    if df.empty:
        raise ValueError("CSV file is empty")

    if "close" not in df.columns:
        raise ValueError("Required column 'close' is missing")

    logging.info(f"Rows loaded: {len(df)}")


    df["rolling_mean"] = (
        df["close"]
        .rolling(window=window)
        .mean()
    )

    logging.info("Rolling mean computed")


    df["signal"] = (
        df["close"] > df["rolling_mean"]
    ).astype(int)


    logging.info("Signal generation completed")
    rows_processed = len(df)

    signal_rate = float(df["signal"].mean())

    latency_ms = int(
        (time.time() - start_time) * 1000
    )

    metrics = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }

    with open(args.output, "w") as f:
        json.dump(metrics, f, indent=2)

    logging.info(f"Metrics summary: {metrics}")
    logging.info("Job completed successfully")

    print(json.dumps(metrics, indent=2))

except Exception as e:
    error_metrics = {
        "version": "v1",
        "status": "error",
        "error_message": str(e)
    }

    with open(args.output, "w") as f:
        json.dump(error_metrics, f, indent=2)

    logging.exception("Job failed")

    print(json.dumps(error_metrics, indent=2))

    sys.exit(1)