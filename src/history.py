import csv
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_HISTORY_FILE = (
    Path(__file__).resolve().parent.parent
    / "results"
    / "calculation_history.csv"
)

FIELDNAMES = [
    "timestamp",
    "operation",
    "inputs",
    "result",
]


def record_calculation(operation, inputs, result, file_path=None):
    """Record a calculation in a CSV history file."""
    if not isinstance(operation, str) or not operation.strip():
        raise ValueError("Operation must be a non-empty string.")

    if not isinstance(inputs, (list, tuple)):
        raise TypeError("Inputs must be provided as a list or tuple.")

    target = Path(file_path) if file_path else DEFAULT_HISTORY_FILE
    target.parent.mkdir(parents=True, exist_ok=True)

    file_exists = target.exists() and target.stat().st_size > 0

    timestamp = datetime.now(timezone.utc).isoformat()

    with target.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "timestamp": timestamp,
            "operation": operation.strip(),
            "inputs": ", ".join(str(value) for value in inputs),
            "result": str(result),
        })

    return target


def read_history(file_path=None):
    """Read and return all recorded calculations."""
    target = Path(file_path) if file_path else DEFAULT_HISTORY_FILE

    if not target.exists():
        return []

    with target.open("r", newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))
