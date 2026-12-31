### Модуль - контроллер в приложении MVP

from my_exceptions.custom_exceptions import (ChoiceMenuError,
                                             AddingDataError,
                                             DeletingDataError)

from services.bd_interaction.bd_manager import BdOperations

from ui.view import UserUi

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
                    data_list = self._model.get_data()
                    self._ui._print_table(data_list)

                case 2:
                    try:
                        new_id, new_login, new_password, new_info = self._ui._validate_adding_data()
                        self._model.add_data(new_id, new_login, new_password, new_info)

                    except AddingDataError as e:
                        self._ui._show_error(e)

                case 3:
                    input_id = self._ui._ask_id_for_delete()
            
                    try:
                        self._model.delete_data(id_for_deleting=input_id)

                    except DeletingDataError as e:
                        self._ui._show_error(e)
        