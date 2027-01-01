### Точка входа проекта

from my_exceptions.custom_exceptions import BaseAppError, DataLoadError

from api_storage.json_interaction import ReadSource, WriteSource

from services.bd_interaction.bd_manager import BdOperations

from ui.view import UserUi

from app_controller import Controller

from config import AppConfig


if __name__ == "__main__":

    # Сборка экземпляров
    try:
        config = AppConfig()

        read_source, write_source = ReadSource(config.bd_path), WriteSource(config.bd_path)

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