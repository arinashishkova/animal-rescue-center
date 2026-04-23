# models/worker.py

from abc import ABC, abstractmethod
from utils.exceptions import InvalidNameError


class Worker(ABC):
    _registry = {}
    worker_type = None

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if cls.worker_type:
            Worker._registry[cls.worker_type.lower()] = cls

    def __init__(self, name: str):
        clean_name = name.strip().title()
        if not clean_name:
            raise InvalidNameError("Worker name cannot be empty.")
        self._name = clean_name
        self._assigned_animal_names = []

    @property
    def name(self) -> str:
        return self._name

    @property
    def assigned_animal_names(self) -> list[str]:
        return self._assigned_animal_names.copy()

    def assign_animal(self, animal_name: str) -> None:
        if animal_name not in self._assigned_animal_names:
            self._assigned_animal_names.append(animal_name)

    def remove_animal(self, animal_name: str) -> None:
        if animal_name in self._assigned_animal_names:
            self._assigned_animal_names.remove(animal_name)

    @property
    def role(self) -> str:
        return self.__class__.__name__

    @abstractmethod
    def can_take_more_animals(self) -> bool:
        pass

    def get_info(self) -> str:
        return f'Name: {self.name}, Role: {self.role}'

    @classmethod
    def create_worker(cls, worker_type: str, name: str):
        worker_class = cls._registry.get(worker_type.lower())
        if not worker_class:
            raise ValueError(f'Unknown worker type: {worker_type}')
        return worker_class(name)

    @classmethod
    def get_available_worker_types(cls) -> list[str]:
        return sorted(cls._registry.keys())


class Keeper(Worker):
    worker_type = 'keeper'

    def can_take_more_animals(self) -> bool:
        return len(self.assigned_animal_names) < 3


class Veterinarian(Worker):
    worker_type = 'veterinarian'

    def can_take_more_animals(self) -> bool:
        return True