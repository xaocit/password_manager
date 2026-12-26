### Датаклассы

from dataclasses import dataclass


@dataclass(frozen=True)
class OnePassword:
    id: str
    login: str
    password: str
    info: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "login": self.login,
            "password": self.password,
            "info": self.info,
        }

    @classmethod
    def from_dict(cls, one_dict: dict) -> "OnePassword":
        return cls(
            id=one_dict["id"],
            login=one_dict["login"],
            password=one_dict["password"],
            info=one_dict["info"],
        )