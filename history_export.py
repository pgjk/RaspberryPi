from io import BytesIO
from typing import Iterable

from openpyxl import Workbook

from history_store import HistoryStore


def create_history_workbook(
    history_store: HistoryStore, sensor_keys: Iterable[str]
) -> BytesIO:
    headers = ["Timestamp", *sensor_keys, "Valve voltage (V)"]
    workbook = Workbook(write_only=True)
    worksheet = workbook.create_sheet("History")
    worksheet.append(headers)
    data_rows_per_sheet = 1_048_575
    rows_in_sheet = 0
    sheet_number = 1

    for row in history_store.iter_all():
        if rows_in_sheet == data_rows_per_sheet:
            sheet_number += 1
            worksheet = workbook.create_sheet(f"History {sheet_number}")
            worksheet.append(headers)
            rows_in_sheet = 0
        worksheet.append(row)
        rows_in_sheet += 1

    output = BytesIO()
    workbook.save(output)
    output.seek(0)
    return output
