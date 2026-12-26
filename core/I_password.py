### Интерфейс датаклассов

from dataclasses import dataclass


@dataclass(frozen=True)
class IOnePassword:
    id: str
    login: str
    password: str
    info: str

    def to_dict(self) -> dict:
        pass

    @classmethod
    def from_dict(cls, one_dict: dict) -> "IOnePassword":
        pass
