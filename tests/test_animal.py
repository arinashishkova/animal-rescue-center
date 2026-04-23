# tests/test_animal.py
import pytest
from utils.exceptions import InvalidNameError
from models.animal import Lion


def test_feed_changes_hungry_state():
    animal = Lion('Simba')

    assert animal.is_hungry is True

    animal.feed()

    assert animal.is_hungry is False


def test_heal_changes_health_state():
    animal = Lion('Simba')

    assert animal.is_healthy is False

    animal.heal()

    assert animal.is_healthy is True


def test_empty_name_raises_error():
    from models.animal import Lion
    with pytest.raises(InvalidNameError):
        Lion('   ')