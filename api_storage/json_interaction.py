### Взаимодействие с внешним .json - файлом

import json


from config import AppConfig

from core.password import OnePassword

class ReadSource:

    def read_data(self) -> dict:
        """Чтение данных из файла"""

        with open(AppConfig.bd_path, 'r') as file:

            data_for_read = json.loads(file.read())

            return [i for i in data_for_read]


class WriteSource:

    def write_data(self, data: dict) -> None:
        """Запись в файл"""

        with open(AppConfig.bd_path, 'w') as file:

            file.write(json.dumps(data, 
                                  ensure_ascii=False, 
                                  indent=4,
                                  ))