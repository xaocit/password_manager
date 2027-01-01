### Взаимодействие с внешним .json - файлом

from pathlib import Path
import json

from src.my_exceptions.custom_exceptions import DataLoadError

from src.config import AppConfig

from src.api_storage.I_json_interaction import IReadSource, IWriteSource


class ReadSource(IReadSource):

    def __init__(self):
        self._file_path = Path(AppConfig.bd_path)

    def read_data(self) -> list[dict]:
        """Чтение данных из файла"""

        if self._file_path.exists():

            try:
                with open(self._file_path, 'r') as file:

                    data_for_read = json.loads(file.read())

                    return [i for i in data_for_read]

            except (json.JSONDecodeError, UnicodeDecodeError) as e:
                raise DataLoadError(f"Файл {self._file_path} поврежден") from e
            
            except OSError as e:
                raise DataLoadError(f"Не удалось прочитать файл {self._file_path}") from e

        return []


class WriteSource(IWriteSource):

    def __init__(self):
        self._file_path = Path(AppConfig.bd_path)

    def write_data(self, data: list[dict]) -> None:
        """Запись в файл"""

        with open(self._file_path, 'w') as file:

            file.write(json.dumps(data, 
                                  ensure_ascii=False, 
                                  indent=4,
                                  ))