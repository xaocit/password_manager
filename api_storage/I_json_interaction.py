### Интерфейс взаимодействия с внешним файлом бд

from abc import ABC, abstractmethod


class IReadSource(ABC):

    @abstractmethod
    def read_data(self) -> dict:
        """Чтение данных из файла"""
        pass


class IWriteSource(ABC):

    @abstractmethod
    def write_data(self, data: dict) -> None:
        """Запись в файл"""
        pass