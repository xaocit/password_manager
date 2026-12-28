### Точка входа проекта

from api_storage.json_interaction import ReadSource, WriteSource

from services.bd_interaction.bd_manager import BdOperations
from services.bd_interaction.crud_operations import CRUDOperations

from ui.view import UserUi


if __name__ == "__main__":

    # Сборка экземпляров

    read_source, write_source = ReadSource(), WriteSource()

    bd_operations = BdOperations(read_service=read_source,
                              write_service=write_source)

    crud_operations = CRUDOperations(bd_manager=bd_operations)

    user_ui = UserUi(bd_operations=bd_operations,
                     crud_operations=crud_operations)
    
    user_ui.print_stream()