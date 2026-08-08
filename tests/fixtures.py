import pytest
import openai
from utils import read_config, create_client, send_request

@pytest.fixture(scope="session")
def config():
    """Загружает конфигурацию из config.json."""
    return read_config("./config.json")

@pytest.fixture(scope="session")
def openai_client(config):
    """Создаёт клиента через create_client."""
    return create_client(config)

@pytest.fixture(scope="session")
def real_response(openai_client, config):
    """Отправляет реальный запрос с контрольной фразой."""
    magic_phrase = "привет медвед"
    prompt = f"Напиши только фразу '{magic_phrase}' и ничего больше."
    model = config.get("model")
    response = send_request(openai_client, model, prompt)
    return response