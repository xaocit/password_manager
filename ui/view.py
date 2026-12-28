### Модуль ui

from services.bd_interaction.I_bd_manager import IBdOperations
from services.bd_interaction.crud_operations import CRUDOperations


class UserUi:

    def __init__(self, bd_operations: IBdOperations, 
                 crud_operations: CRUDOperations):
        
        self._crud_operatons = crud_operations
        self._bd_operations = bd_operations

    def print_stream(self):
        print("Здравствуйте! Что вы хотите сделать?")

        while True:
            print("1. Вывести список")
            print("2. Добавить данные")
            print("3. Удалить данные")

            choice = int(input())

            match choice:
                case 1:
                    lst_for_display = self._bd_operations.get_data()

                    for psw in lst_for_display:
                        print(psw.id, psw.login, psw.password, psw.info)

                case 2:
                    print("Введите строку в формате <id> <login> <password> <info> (без знаков <>): ")
                    new_id, new_login, new_password, new_info = input().split(None, 3)

                    self._crud_operatons.add_data(new_id, new_login, new_password, new_info)

                case 3:
                    print("Введите id поля для удаления: ")
                    input_id = input()
                    self._crud_operatons.delete_data(id_for_deleting=input_id)

                case _:
                    print("Неверный выбор! Завершение приложения!!!")
                    break