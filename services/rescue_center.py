# services/rescue_center.py
from models.animal import Animal
from models.worker import Worker, Keeper, Veterinarian
from utils.exceptions import (
    AnimalNotFoundError,
    WorkerNotFoundError,
    AnimalAlreadyExistsError,
    WorkerAlreadyExistsError,
    InvalidAnimalTypeError,
    InvalidWorkerTypeError,
    AssignmentError,
    ActionError,
)

class RescueCenter:
    def __init__(self, storage_service):
        self._storage_service = storage_service
        self._animals = []
        self._workers = []
        self._load_data()

    @property
    def animals(self):
        return self._animals.copy()

    @property
    def workers(self):
        return self._workers.copy()

    def _load_data(self):
        data = self._storage_service.load_data()

        self._animals = []
        for item in data['animals']:
            try:
                animal = Animal.create_animal(item['type'], item['name'])
                if not item.get('is_hungry', True):
                    animal.feed()
                if item.get('is_healthy', False):
                    animal.heal()
                self._animals.append(animal)
            except ValueError:
                continue

        self._workers = []
        for item in data['workers']:
            try:
                worker = Worker.create_worker(item['type'], item['name'])
                for animal_name in item.get('assigned_animals', []):
                    worker.assign_animal(animal_name)
                self._workers.append(worker)
            except ValueError:
                continue

    def save(self):
        data = {
            'animals': [
                {
                    'type': animal.__class__.animal_type,
                    'name': animal.name,
                    'is_hungry': animal.is_hungry,
                    'is_healthy': animal.is_healthy,
                }
                for animal in self._animals
            ],
            'workers': [
                {
                    'type': worker.__class__.worker_type,
                    'name': worker.name,
                    'assigned_animals': worker.assigned_animal_names,
                }
                for worker in self._workers
            ]
        }
        self._storage_service.save_data(data)

    def add_animal(self, animal_type: str, name: str) -> str:
        if any(animal.name.lower() == name.lower() for animal in self._animals):
            raise AnimalAlreadyExistsError(f'Animal with name \'{name}\' already exists.')

        try:
            animal = Animal.create_animal(animal_type, name)
        except ValueError:
            raise InvalidAnimalTypeError(f'Invalid animal type: {animal_type}')

        self._animals.append(animal)
        self.save()
        return f'{animal.species} named {animal.name} was added.'

    def release_animal(self, animal_name: str) -> str:
        animal = self.find_animal_by_name(animal_name)

        if animal.is_hungry or not animal.is_healthy:
            raise ActionError('Animal must be fed and healthy before release.')

        self._animals.remove(animal)

        for worker in self._workers:
            worker.remove_animal(animal.name)

        self.save()
        return f'{animal.name} was released.'

    def add_worker(self, worker_type: str, name: str) -> str:
        if any(worker.name.lower() == name.lower() for worker in self._workers):
            raise WorkerAlreadyExistsError(f'Worker with name \'{name}\' already exists.')

        try:
            worker = Worker.create_worker(worker_type, name)
        except ValueError:
            raise InvalidWorkerTypeError(f'Invalid worker type: {worker_type}')

        self._workers.append(worker)
        self.save()
        return f'{worker.role} named {worker.name} was hired.'

    def fire_worker(self, worker_name: str) -> str:
        worker = self.find_worker_by_name(worker_name)
        self._workers.remove(worker)
        self.save()
        return f'{worker.role} named {worker.name} was fired.'

    def find_animal_by_name(self, name: str):
        for animal in self._animals:
            if animal.name.lower() == name.lower():
                return animal
        raise AnimalNotFoundError(f'Animal \'{name}\' not found.')

    def find_worker_by_name(self, name: str):
        for worker in self._workers:
            if worker.name.lower() == name.lower():
                return worker
        raise WorkerNotFoundError(f'Worker \'{name}\' not found.')

    def assign_worker_to_animal(self, worker_name: str, animal_name: str) -> str:
        worker = self.find_worker_by_name(worker_name)
        animal = self.find_animal_by_name(animal_name)

        if animal.name in worker.assigned_animal_names:
            raise AssignmentError(f'{worker.name} is already assigned to {animal.name}.')

        if not worker.can_take_more_animals():
            raise AssignmentError(f'{worker.role} {worker.name} cannot take more animals.')

        worker.assign_animal(animal.name)
        self.save()
        return f'{worker.role} {worker.name} was assigned to {animal.name}.'

    def feed_animal(self, worker_name: str, animal_name: str) -> str:
        worker = self.find_worker_by_name(worker_name)
        animal = self.find_animal_by_name(animal_name)

        if not isinstance(worker, Keeper):
            raise ActionError(f'{worker.name} is not a keeper.')

        if animal.name not in worker.assigned_animal_names:
            raise AssignmentError(f'{worker.name} is not assigned to {animal.name}.')

        if not animal.is_hungry:
            raise ActionError(f'{animal.name} is already fed.')

        animal.feed()
        self.save()
        return f'{worker.name} fed {animal.name}.'

    def heal_animal(self, worker_name: str, animal_name: str) -> str:
        worker = self.find_worker_by_name(worker_name)
        animal = self.find_animal_by_name(animal_name)

        if not isinstance(worker, Veterinarian):
            raise ActionError(f'{worker.name} is not a veterinarian.')

        if animal.name not in worker.assigned_animal_names:
            raise AssignmentError(f'{worker.name} is not assigned to {animal.name}.')

        if animal.is_healthy:
            raise ActionError(f'{animal.name} is already healthy.')

        animal.heal()
        self.save()
        return f'{worker.name} healed {animal.name}.'

    def list_animals(self):
        if not self._animals:
            return ['No animals in the center.']
        return [
            f'{index}. {animal.get_info()}'
            for index, animal in enumerate(self._animals, start=1)
        ]

    def list_workers(self):
        if not self._workers:
            return ['No workers in the center.']
        return [
            f'{index}. {worker.get_info()}'
            for index, worker in enumerate(self._workers, start=1)
        ]

    def show_assignments(self):
        if not self._workers:
            return ['No workers in the center.']

        result = []
        for index, worker in enumerate(self._workers, start=1):
            assigned = ', '.join(worker.assigned_animal_names)
            if not assigned:
                assigned = 'No assigned animals'
            result.append(f'{index}. {worker.name} ({worker.role}) -> {assigned}')
        return result