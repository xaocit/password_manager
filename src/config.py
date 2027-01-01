### Файл с настройками

from pathlib import Path

class AppConfig:

    BASE_DIR = Path(__file__).resolve().parent
    bd_path = BASE_DIR / "bd_passwords.json"

    test_bd_file = "test_bd.json"