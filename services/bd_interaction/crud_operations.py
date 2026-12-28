### Модуль, отвечающий за crud-операции (бизнес-логика и пр.)

from core.password import OnePassword
from .I_bd_manager import IBdOperations

class CRUDOperations:

    def __init__(self, bd_manager: IBdOperations):
        self._bd_manager = bd_manager


    def add_data(self, *new_element: tuple) -> None:

        list_for_changing = self._bd_manager.get_data()
        list_for_changing.append(OnePassword(*new_element))

        self._bd_manager.save(list_for_changing)

    def delete_data(self, id_for_deleting: str) -> None:

        existing_list = self._bd_manager.get_data()


        index_for_deleting = 0

        for i in existing_list:

            if i.id == id_for_deleting:
                del existing_list[index_for_deleting]
                break

            index_for_deleting += 1


        self._bd_manager.save(existing_list)