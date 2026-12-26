### Интерфейс взаимодействия с внешним файлом бд

from abc import ABC


class IReadSource(ABC):

    def read_data(self) -> dict:
        """Чтение данных из файла"""
        pass


class IWriteSource(ABC):

    def write_data(self, data: dict) -> None:
        """Запись в файл"""
        pass