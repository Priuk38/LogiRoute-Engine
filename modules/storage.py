
"""Modul penyimpanan paket baru ke CSV."""

import csv
from pathlib import Path

from modules.data_loader import REQUIRED_COLUMNS

NEW_PACKAGES_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "paket_baru.csv"
)


def save_new_package(package):
    """Menyimpan satu paket baru ke CSV."""

    NEW_PACKAGES_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    file_exists = NEW_PACKAGES_FILE.exists()
    write_header = (
        not file_exists
        or NEW_PACKAGES_FILE.stat().st_size == 0
    )

    with open(
        NEW_PACKAGES_FILE,
        "a",
        encoding="utf-8",
        newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=REQUIRED_COLUMNS
        )

        if write_header:
            writer.writeheader()

        writer.writerow(package)
