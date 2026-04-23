# models/animal.py

from abc import ABC
from utils.exceptions import InvalidNameError


class Animal(ABC):
    _registry = {}
    animal_type = None

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if cls.animal_type:
            Animal._registry[cls.animal_type.lower()] = cls

    def __init__(self, name: str, is_hungry: bool = True, is_healthy: bool = False):
        clean_name = name.strip().title()
        if not clean_name:
            raise InvalidNameError("Animal name cannot be empty.")
        self._name = clean_name
        self._is_hungry = is_hungry
        self._is_healthy = is_healthy

    @property
    def name(self) -> str:
        return self._name

    @property
    def is_hungry(self) -> bool:
        return self._is_hungry

    @property
    def is_healthy(self) -> bool:
        return self._is_healthy

    def feed(self) -> None:
        self._is_hungry = False

    def heal(self) -> None:
        self._is_healthy = True

    @property
    def species(self) -> str:
        return self.__class__.__name__

    def get_info(self) -> str:
        return (
            f'Name: {self.name}, '
            f'Species: {self.species}, '
            f'Hungry: {self.is_hungry}, '
            f'Healthy: {self.is_healthy}'
        )

    @classmethod
    def create_animal(cls, animal_type: str, name: str):
        animal_class = cls._registry.get(animal_type.lower())
        if not animal_class:
            raise ValueError(f'Unknown animal type: {animal_type}')
        return animal_class(name)

    @classmethod
    def get_available_animal_types(cls) -> list[str]:
        return sorted(cls._registry.keys())


class Lion(Animal):
    animal_type = 'lion'


class Fox(Animal):
    animal_type = 'fox'


class Rabbit(Animal):
    animal_type = 'rabbit'