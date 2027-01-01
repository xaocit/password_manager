### Модуль тестировки функций загрузки/сохранения в файл

import pytest
import json


from src.my_exceptions.custom_exceptions import DataLoadError

from src.config import AppConfig


def test_write_data_and_read(repo_read, repo_write, sample_list_bd):
    """Проверка совпадения сохранённых данных и выгруженных"""

    repo_write.write_data(sample_list_bd)

    loaded_bd = repo_read.read_data()

    assert loaded_bd == sample_list_bd


def test_empty_file(repo_read, repo_write):
    """Проверка сохранения и выгрузки пустого файла бд"""

    repo_write.write_data([])

    loaded_bd = repo_read.read_data()

    assert loaded_bd == []

def test_exception_from_incorrect_bd_file(tmp_path, repo_read, repo_write):
    """Проверка исключения при неккоректных данных json"""

    bad_file = tmp_path / AppConfig.test_bd_file
    bad_file.parent.mkdir(parents=True, exist_ok=True)
    bad_file.write_text('{"broken": [1, 2,', encoding="utf-8")

    with pytest.raises(DataLoadError) as exc_info:
        repo_read.read_data()

    assert "Возникла ошибка при попытке загрузки данных в бд" in str(exc_info.value)
