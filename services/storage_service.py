# services/storage_service.py
import json
import os

class StorageService:
    def __init__(self, file_path: str):
        self._file_path = file_path

    def load_data(self) -> dict:
        default_data = {
            'animals': [],
            'workers': []
        }

        if not os.path.exists(self._file_path):
            return default_data

        with open(self._file_path, 'r', encoding='utf-8') as file:
            try:
                data = json.load(file)
                return {
                    'animals': data.get('animals', []),
                    'workers': data.get('workers', [])
                }
            except json.JSONDecodeError:
                return default_data

    def save_data(self, data: dict) -> None:
        os.makedirs(os.path.dirname(self._file_path), exist_ok=True)
        with open(self._file_path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)