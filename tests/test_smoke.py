
def test_addition():
    assert 1 + 1 == 2

def test_string_upper():
    assert "sdet".upper() == "SDET"
    
def test_sample_payload(sample_payload):
    assert sample_payload["name"] == "demo"
    assert sample_payload["value"] == 1

def test_project_root(project_root):
    assert project_root.name == "Angie-Plus"

import pytest


@pytest.mark.parametrize(
    "text, expected",
    [
        ("sdet", "SDET"),
        ("api", "API"),
        ("", ""),
    ],
)
def test_text_upper(text, expected):
    assert text.upper() == expected

import logging

logger = logging.getLogger(__name__)

@pytest.mark.smoke
def test_smoke():
    logger.info("冒烟用例开始")
    # 保留原来的断言
    logger.info("冒烟用例结束")
