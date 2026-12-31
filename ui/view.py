### Модуль ui

from prettytable import PrettyTable


from my_exceptions.custom_exceptions import (ChoiceMenuError,
                                             AddingDataError, 
                                             DeletingDataError)

from services.bd_interaction.bd_manager import BdOperations


class UserUi:

    def __init__(self, bd_operations: BdOperations):
        
        self._bd_operations = bd_operations


    def run_stream(self):

        print("Здравствуйте! Что вы хотите сделать?")

        while True:
            self.print_first_menu()

            try:
                choice = self.validate_choice_in_menu(1, 3)

            except ChoiceMenuError as e:
                print(e)
                print()
                continue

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

                    try:
                        new_id, new_login, new_password, new_info = self.validate_adding_data()
                        self._bd_operations.add_data(new_id, new_login, new_password, new_info)

                    except AddingDataError as e:
                        print(e)
                        print()

                case 3:
                    print("Введите id поля для удаления: ")
                    input_id = input()

                    try:
                        self._bd_operations.delete_data(id_for_deleting=input_id)

                    except DeletingDataError as e:
                        print(e)
                        print()


    def validate_choice_in_menu(self, start: int, end: int) -> int:

        try:
            choice = int(input())
            
            if not (start <= choice <= end):
                raise ChoiceMenuError(f"Выберите пункт в диапазоне: {start}-{end} !!!")
            
            else:
                return choice

        except ValueError:
            raise ChoiceMenuError("Напишите число !!!")

    def validate_adding_data(self, count_of_seps : int = 3, sep : str = " ") -> tuple[str, str, str, str]:

        try:
            new_id, new_login, new_password, new_info = input().split(sep, count_of_seps)
            return (new_id, new_login, new_password, new_info)

        except ValueError:
            raise AddingDataError()

    def print_first_menu(self):

        print("1. Вывести список")
        print("2. Добавить данные")
        print("3. Удалить данные")
