### Модуль, который передаёт данные из view в model, и наоборот

from core.password import OnePassword

from api_storage.I_json_interaction import IReadSource, IWriteSource


class BdOperations:

    def __init__(self, read_service: IReadSource, write_service: IWriteSource):

        self._read_service = read_service
        self._write_service = write_service

        self._data_with_passwords = self.load()


    def get_data(self):
        return self._data_with_passwords

    def set_data(self, data_for_updating: list[OnePassword]):
        self._data_with_passwords = data_for_updating


    def load(self) -> list[OnePassword]:
        """Загрузка данных из бд в list"""

        return [OnePassword.from_dict(one_dict) for one_dict in self._read_service.read_data()]
        

    def save(self, new_data: list[OnePassword]) -> None:
        """Сохранение данных в бд из list"""

        serialized_data = [i.to_dict() for i in new_data]

        self._write_service.write_data(data=serialized_data)