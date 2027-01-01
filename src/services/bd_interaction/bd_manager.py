### Модуль, который передаёт данные из view в model, и наоборот

from src.my_exceptions.custom_exceptions import DeletingDataError

from src.core.password import OnePassword

from src.api_storage.I_json_interaction import IReadSource, IWriteSource


class BdOperations:

    def __init__(self, read_service: IReadSource, write_service: IWriteSource):

        self._read_service = read_service
        self._write_service = write_service

        self._data_with_passwords = self._load()


    def get_data(self):
        return self._data_with_passwords


    def _load(self) -> list[OnePassword]:
        """Загрузка данных из бд в list"""

        return [OnePassword.from_dict(one_dict) for one_dict in self._read_service.read_data()]        

    def _save(self) -> None:
        """Сохранение данных в бд из list"""

        serialized_data = [i.to_dict() for i in self._data_with_passwords]

        self._write_service.write_data(data=serialized_data)


    ### ОПЕРАЦИИ CRUD ###


    def add_data(self, *new_element: tuple) -> None:

        self._data_with_passwords.append(OnePassword(*new_element))

        self._save()

    def delete_data(self, id_for_deleting: str) -> None:

        index_for_deleting = 0
        is_deleted = False

        for i in self._data_with_passwords:

            if i.id == id_for_deleting:
                del self._data_with_passwords[index_for_deleting]
                is_deleted = True
                break

            index_for_deleting += 1

        if is_deleted:
            self._save()

        else:
            raise DeletingDataError("Нет такого id в базе !!!")