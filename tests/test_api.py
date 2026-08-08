import pytest
from openai import OpenAI
from openai.types.chat import ChatCompletion
from utils import extract_answer   # или extract_answer, если она называется так

pytest_plugins = ["tests.fixtures"]

EXPECTED_PHRASE = "привет медвед"

def test_openai_client_is_instance(openai_client):
    assert isinstance(openai_client, OpenAI)

def test_real_response_is_chat_completion(real_response):
    assert isinstance(real_response, ChatCompletion)

def test_extracted_response_is_string(real_response):
    extracted = extract_answer(real_response)
    assert isinstance(extracted, str)

def test_extracted_response_not_empty(real_response):
    extracted = extract_answer(real_response)
    assert extracted.strip() != ""

def test_response_contains_magic_phrase(real_response):
    extracted = extract_answer(real_response)
    normalized_response = extracted.casefold().strip()
    normalized_expected = EXPECTED_PHRASE.casefold().strip()
    assert normalized_expected in normalized_response