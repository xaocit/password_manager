### Модуль ui

from prettytable import PrettyTable


from src.my_exceptions.custom_exceptions import (ChoiceMenuError,
                                             AddingDataError, 
                                             DeletingDataError)

from src.core.password import OnePassword

from src.services.bd_interaction.bd_manager import BdOperations


class UserUi:

    def __init__(self):
        pass

    def _print_hello(self):
        print("Здравствуйте! Что вы хотите сделать?")

    def _print_first_menu(self):

        print("1. Вывести список")
        print("2. Добавить данные")
        print("3. Удалить данные")

    def _print_table(self, data_list: list["OnePassword"]):

        table_data = PrettyTable()
        table_data.field_names = ["id", "login", "password", "Info"]

        for psw in data_list:
            table_data.add_row([psw.id, psw.login, psw.password, psw.info])

        table_data.align["id"] = "l"

        print(table_data)


    def _ask_id_for_delete(self) -> int:
        print("Введите id поля для удаления: ")
        input_id = input()
        return input_id


    def _validate_choice_in_menu(self, start: int, end: int) -> int:

        try:
            choice = int(input())
            
            if not (start <= choice <= end):
                raise ChoiceMenuError(f"Выберите пункт в диапазоне: {start}-{end} !!!")
            
            else:
                return choice

        except ValueError:
            raise ChoiceMenuError("Напишите число !!!")

    def _validate_adding_data(self, count_of_seps : int = 3, sep : str = " ") -> tuple[str, str, str, str]:

        try:
            print("Введите строку для добавления в формате - <id> <логин> <пароль> <домен>: ")
            new_id, new_login, new_password, new_info = input().split(sep, count_of_seps)
            return (new_id, new_login, new_password, new_info)

        except ValueError:
            raise AddingDataError()


    def _show_error(self, e: str):

        print()
        print(e)
        print()