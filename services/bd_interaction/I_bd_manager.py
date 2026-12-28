### Интерфейс модуля, который передаёт данные из view в model, и наоборот

from core.password import OnePassword

from api_storage.json_interaction import ReadSource, WriteSource


class IBdOperations:

    def __init__(self, read_service: ReadSource, write_service: WriteSource):
        pass


    def get_data(self) -> list[dict]:
        pass

    def set_data(self, data_for_updating: list[dict]):
        pass


    def load(self) -> list[OnePassword]:
        """Загрузка данных из бд в list"""
        pass
        

    def save(self, data: list[OnePassword]):
        """Сохранение данных в бд из list"""
        pass
        