### Модуль пользовательских исключений

class BaseAppError(Exception):

    def __init__(self, msg: str = ""):
        self.msg = msg 

    def __str__(self):
        return self.msg


class DataLoadError(BaseAppError):

    def __init__(self, msg: str = ""):
        self.msg = f"Возникла ошибка при попытке загрузки данных в бд: {msg} !!! "

    def __str__(self):
        return self.msg


class AddingDataError(BaseAppError):

    def __init__(self, msg: str = ""):
        self.msg = f"Возникла ошибка при попытке добавления данных в бд !!! Пересмотрите формат строки, необходимой для ввода."

    def __str__(self):
        return self.msg

class DeletingDataError(BaseAppError):

    def __init__(self, msg: str = ""):
        self.msg = f"Возникла ошибка при попытке удаления данных в бд: {msg}"

    def __str__(self):
        return self.msg


class ChoiceMenuError(BaseAppError):

    def __init__(self, msg: str = ""):
        self.msg = f"Возникла ошибка при попытке выбрать пункт меню: {msg}"

    def __str__(self):
        return self.msg