### Точка входа проекта

from my_exceptions.custom_exceptions import BaseAppError, DataLoadError

from api_storage.json_interaction import ReadSource, WriteSource

from services.bd_interaction.bd_manager import BdOperations

from ui.view import UserUi


if __name__ == "__main__":

    # Сборка экземпляров
    try:
        read_source, write_source = ReadSource(), WriteSource()

        bd_operations = BdOperations(read_service=read_source,
                                write_service=write_source)

        user_ui = UserUi(bd_operations=bd_operations)

        # Обрабатываем все прочие ошибки, которые явно не поймали

        user_ui.run_stream()

    except DataLoadError as e:
        print()
        print("Ошибка загрузки файла с бд в программу !!!")

    except BaseAppError as e:
        print()
        print("Возникла аварийная ошибка !!!")

    finally:
        print("Завершение работы приложения...")