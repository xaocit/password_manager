### Модуль ui

from prettytable import PrettyTable


from services.bd_interaction.bd_manager import BdOperations


class UserUi:

    def __init__(self, bd_operations: BdOperations):
        
        self._bd_operations = bd_operations


    def run_stream(self):

        print("Здравствуйте! Что вы хотите сделать?")

        while True:
            self.print_first_menu()
            choice = int(input())

            match choice:
                case 1:
                    lst_for_display = self._bd_operations.get_data()

                    table_data = PrettyTable()
                    table_data.field_names = ["id", "login", "password", "Info"]

                    for psw in lst_for_display:
                        table_data.add_row([psw.id, psw.login, psw.password, psw.info])

                    table_data.align["id"] = "l"

                    print(table_data)

                case 2:
                    print("Введите строку в формате <id> <login> <password> <info> (без знаков <>): ")
                    new_id, new_login, new_password, new_info = input().split(None, 3)

                    self._bd_operations.add_data(new_id, new_login, new_password, new_info)

                case 3:
                    print("Введите id поля для удаления: ")
                    input_id = input()
                    self._bd_operations.delete_data(id_for_deleting=input_id)

                case _:
                    print("Неверный выбор! Завершение приложения!!!")
                    break

    def print_first_menu(self):

        print("1. Вывести список")
        print("2. Добавить данные")
        print("3. Удалить данные")
