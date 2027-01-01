### Модуль с фикстурами 

import pytest


from src.api_storage.json_interaction import (ReadSource,
                                               WriteSource)
from src.config import AppConfig

@pytest.fixture
def repo_read(tmp_path):
    return ReadSource(tmp_path / AppConfig.test_bd_file)

@pytest.fixture
def repo_write(tmp_path):
    return WriteSource(tmp_path / AppConfig.test_bd_file)


@pytest.fixture
def sample_list_bd():
    return [
    {
        "id": "1",
        "login": "leonid",
        "password": "c34795167",
        "info": "Google-аккаунт"
    },
    {
        "id": "2",
        "login": "semenvav",
        "password": "54321",
        "info": "youtobe-аккаунт"
    },
    {
        "id": "3",
        "login": "youri",
        "password": "kiroba1689",
        "info": "Google"
    }
]