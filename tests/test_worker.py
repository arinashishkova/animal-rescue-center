# tests/test_worker.py

from models.worker import Keeper, Veterinarian


def test_keeper_cannot_take_more_than_three_animals():
    keeper = Keeper('Anna')

    keeper.assign_animal('Simba')
    keeper.assign_animal('Ruby')
    keeper.assign_animal('Snow')

    assert keeper.can_take_more_animals() is False


def test_veterinarian_has_no_limit():
    vet = Veterinarian('Mark')

    for i in range(10):
        vet.assign_animal(f'Animal{i}')

    assert vet.can_take_more_animals() is True