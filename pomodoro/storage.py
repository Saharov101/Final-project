import csv
import json
import os


class StorageManager:
    def __init__(self, data_folder="data"):
        self.data_folder = data_folder
        self.json_path = os.path.join(data_folder, "progress.json")
        self.csv_path = os.path.join(data_folder, "history.csv")

        os.makedirs(data_folder, exist_ok=True)

    def save_json(self, slots):
        data = []

        for slot in slots:
            data.append(slot.to_dict())

        with open(self.json_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_json(self):
        if not os.path.exists(self.json_path):
            return []

        with open(self.json_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def export_csv(self, slots):
        fieldnames = [
            "slot_id",
            "duration_minutes",
            "slot_type",
            "completed",
            "created_at",
        ]

        with open(self.csv_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for slot in slots:
                writer.writerow(slot.to_dict())