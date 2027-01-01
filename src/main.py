### Точка входа проекта

from src.my_exceptions.custom_exceptions import BaseAppError, DataLoadError

from src.api_storage.json_interaction import ReadSource, WriteSource

from src.services.bd_interaction.bd_manager import BdOperations

from src.ui.view import UserUi

from src.app_controller import Controller


if __name__ == "__main__":

    # Сборка экземпляров
    try:
        read_source, write_source = ReadSource(), WriteSource()

        bd_operations = BdOperations(read_service=read_source,
                                write_service=write_source)

        user_ui = UserUi()


        app_controller = Controller(ui=user_ui,
                                    model=bd_operations)

        app_controller._run_stream()

    except DataLoadError as e:
        print()
        print("Ошибка загрузки файла с бд в программу !!!")

    # Обрабатываем все прочие ошибки, которые явно не поймали
    except BaseAppError as e:
        print()
        print("Возникла аварийная ошибка !!!")

    finally:
        print("Завершение работы приложения...")