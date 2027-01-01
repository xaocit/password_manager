### Модуль - контроллер в приложении MVP

from src.my_exceptions.custom_exceptions import (ChoiceMenuError,
                                             AddingDataError,
                                             DeletingDataError)

from src.services.bd_interaction.bd_manager import BdOperations

from src.ui.view import UserUi

class Controller:

    def __init__(self, ui: UserUi, model: BdOperations):

        self._ui = ui
        self._model = model

    def _run_stream(self):

        self._ui._print_hello()

        while True:

            self._ui._print_first_menu()

            try:
                choice = self._ui._validate_choice_in_menu(1, 3)

            except ChoiceMenuError as e:
                print(e)
                print()
                continue


            match choice:

                case 1:
                    self._handle_print()

                case 2:
                    self._handle_add_item()

                case 3:
                    self._handle_delete_item()


    def _handle_print(self):

        data_list = self._model.get_data()
        self._ui._print_table(data_list)

    def _handle_add_item(self):

        try:
            new_id, new_login, new_password, new_info = self._ui._validate_adding_data()
            self._model.add_data(new_id, new_login, new_password, new_info)

        except AddingDataError as e:
            self._ui._show_error(e)

    def _handle_delete_item(self):

        input_id = self._ui._ask_id_for_delete()

        try:
            self._model.delete_data(id_for_deleting=input_id)

        except DeletingDataError as e:
            self._ui._show_error(e)
