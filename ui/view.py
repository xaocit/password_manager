### Модуль ui

from services.bd_interaction.I_bd_manager import IBdOperations


class UserUi:

    def __init__(self, bd_operations: IBdOperations):
        self._bd_operations = bd_operations

    def print_bd(self):
        print("Здравствуйте! Вы хотите загрузить данные?")

        answer = input()

        if answer == "Да":

            bd = self._bd_operations.load()

            print("id login password info")
            for i in bd:
                print(i.id, i.login, i.password, i.info)

        else:
            print("Завершаем приложение!!! ")