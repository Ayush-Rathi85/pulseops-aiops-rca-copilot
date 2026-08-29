"""Generate Evidently data drift report for a service."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from evidently.metric_preset import DataDriftPreset
from evidently.report import Report
from sqlalchemy import create_engine, text

from app.settings import load_settings


def load_measurements(service_id: str, limit: int) -> pd.DataFrame:
    """Load recent measurements for a given service.

    Args:
        service_id: Service identifier filtering the measurements table.
        limit: Maximum number of rows to retrieve.

    Returns:
        Dataframe with timestamp and value columns.
    """

    settings = load_settings()
    engine = create_engine(settings.effective_db_url, future=True)
    query = text(
        """
        SELECT ts, y
        FROM measurements
        WHERE service_id = :service_id
        ORDER BY ts DESC
        LIMIT :limit
        """
    )
    with engine.connect() as connection:
        df = pd.read_sql(query, connection, params={"service_id": service_id, "limit": limit})
    df.sort_values("ts", inplace=True)
    return df


def generate_report(service_id: str, window_ref: int, window_cur: int) -> None:
    """Generate and persist the Evidently report.

    Args:
        service_id: Service identifier for which to generate the report.
        window_ref: Number of reference samples.
        window_cur: Number of current samples.

    Raises:
        RuntimeError: If insufficient data is available.
    """

    total = window_ref + window_cur
    df = load_measurements(service_id, total)
    if len(df) < total:
        raise RuntimeError("Not enough data to generate report.")
    reference = df.iloc[:window_ref]
    current = df.iloc[window_ref : window_ref + window_cur]

    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=reference, current_data=current)
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)
    output_path = reports_dir / "latest.html"
    report.save_html(output_path)
    print(f"Report written to {output_path}")


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments.

    Returns:
        Parsed arguments namespace.
    """

    parser = argparse.ArgumentParser(description="Generate Evidently drift report.")
    parser.add_argument("--service-id", required=True)
    parser.add_argument("--window-ref", type=int, default=500)
    parser.add_argument("--window-cur", type=int, default=200)
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_args()
    generate_report(arguments.service_id, arguments.window_ref, arguments.window_cur)
