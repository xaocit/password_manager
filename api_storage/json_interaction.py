### Взаимодействие с внешним .json - файлом

from pathlib import Path
import json


from config import AppConfig

from api_storage.I_json_interaction import IReadSource, IWriteSource


class ReadSource(IReadSource):

    def read_data(self) -> list[dict]:
        """Чтение данных из файла"""

        if Path(AppConfig.bd_path).exists():
            with open(AppConfig.bd_path, 'r') as file:

                data_for_read = json.loads(file.read())

                return [i for i in data_for_read]

        return []


class WriteSource(IWriteSource):

    def write_data(self, data: list[dict]) -> None:
        """Запись в файл"""

        with open(AppConfig.bd_path, 'w') as file:

            file.write(json.dumps(data, 
                                  ensure_ascii=False, 
                                  indent=4,
                                  ))