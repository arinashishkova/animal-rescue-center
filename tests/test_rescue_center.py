# tests/test_rescue_center.py
import pytest

from services.storage_service import StorageService
from services.rescue_center import RescueCenter
from utils.exceptions import ActionError


@pytest.fixture
def center(tmp_path):
    test_file = tmp_path / 'test_center_data.json'
    storage = StorageService(str(test_file))
    return RescueCenter(storage)


def test_assign_worker_to_animal(center):
    center.add_animal('lion', 'Simba')
    center.add_worker('keeper', 'Anna')

    result = center.assign_worker_to_animal('Anna', 'Simba')

    assert result == 'Keeper Anna was assigned to Simba.'


def test_release_animal_requires_fed_and_healthy(center):
    center.add_animal('fox', 'Ruby')

    with pytest.raises(ActionError):
        center.release_animal('Ruby')


def test_release_animal_works_when_fed_and_healthy(center):
    center.add_animal('rabbit', 'Snow')
    center.add_worker('keeper', 'Anna')
    center.add_worker('veterinarian', 'Mark')

    center.assign_worker_to_animal('Anna', 'Snow')
    center.assign_worker_to_animal('Mark', 'Snow')

    center.feed_animal('Anna', 'Snow')
    center.heal_animal('Mark', 'Snow')

    result = center.release_animal('Snow')

    assert result == 'Snow was released.'