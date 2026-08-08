import pytest

pytest_plugins = ["tests.fixtures"]

REQUIRED_KEYS = ["api_key", "base_url", "model"]

def test_config_is_dict(config):
    assert isinstance(config, dict), "Конфигурация должна быть словарём"

@pytest.mark.parametrize("key", REQUIRED_KEYS)
def test_config_contains_required_keys(config, key):
    assert key in config, f"Отсутствует обязательный ключ '{key}'"

def test_required_string_keys_are_strings(config):
    for key in REQUIRED_KEYS:
        value = config.get(key)
        if key in config:
            assert isinstance(value, str), f"Ключ '{key}' должен быть строкой"

def test_required_string_values_not_empty_after_strip(config):
    for key in REQUIRED_KEYS:
        value = config.get(key)
        if key in config and isinstance(value, str):
            stripped = value.strip()
            assert stripped != "", f"Ключ '{key}' не должен быть пустым"