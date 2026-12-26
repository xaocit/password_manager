### Модуль, который передаёт данные из view в model, и наоборот

from core.password import OnePassword

from api_storage.json_interaction import ReadSource, WriteSource

class BdOperations:

    def __init__(self, read_service: ReadSource, write_service: WriteSource):

        self._read_service = read_service
        self._write_service = write_service


    def load(self) -> list[OnePassword]:
        """Загрузка данных из бд в list"""

        loaded_data = self._read_service.read_data()
        return [OnePassword.from_dict(one_dict) for one_dict in loaded_data]
        

    def save(self, data):
        """Сохранение данных в бд из list"""
        pass
        