### Модуль, который передаёт данные из view в model, и наоборот

from core.password import OnePassword

from api_storage.I_json_interaction import IReadSource, IWriteSource


class BdOperations:

    def __init__(self, read_service: IReadSource, write_service: IWriteSource):

        self._read_service = read_service
        self._write_service = write_service


    def load(self) -> list[OnePassword]:
        """Загрузка данных из бд в list"""

        loaded_data = self._read_service.read_data()
        return [OnePassword.from_dict(one_dict) for one_dict in loaded_data]
        

    def save(self, data):
        """Сохранение данных в бд из list"""
        pass
        