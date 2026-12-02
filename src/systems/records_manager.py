import json
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[2]
RECORDS_DIR = PROJECT_DIR / "data"
RECORDS_FILE = RECORDS_DIR / "records.json"


class RecordsManager:
    def load_records(self):
        if not RECORDS_FILE.exists():
            return []

        with open(RECORDS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    def save_records(self, records):
        RECORDS_DIR.mkdir(parents=True, exist_ok=True)

        with open(RECORDS_FILE, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4, ensure_ascii=False)

    def add_record(self, name, score):
        records = self.load_records()

        records.append({
            "name": name,
            "score": score
        })

        records.sort(
            key=lambda record: record["score"],
            reverse=True
        )

        records = records[:10]

        self.save_records(records)

        return records