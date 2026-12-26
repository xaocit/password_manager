### Файл с настройками

from pathlib import Path

class AppConfig:

    bd_path = Path.cwd() / Path("bd_passwords.json")