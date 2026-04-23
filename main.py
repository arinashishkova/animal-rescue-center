#  main.py

from services.storage_service import StorageService
from services.rescue_center import RescueCenter
from utils.exceptions import RescueCenterError


def print_menu():
    print('\n----- ANIMAL RESCUE CENTER -----')
    print('1. Add animal')
    print('2. Show animals')
    print('3. Hire worker')
    print('4. Show workers')
    print('5. Assign worker to animal')
    print('6. Feed animal')
    print('7. Heal animal')
    print('8. Release animal')
    print('9. Show assignments')
    print('10. Exit')


def main():
    storage_service = StorageService('data/center_data.json')
    center = RescueCenter(storage_service)

    while True:
        print_menu()
        choice = input('Choose an option: ').strip().lower()

        try:
            if choice in ('1', 'add animal', 'add'):
                animal_types = ', '.join(Animal.get_available_animal_types())
                animal_type = input(f'Animal type ({animal_types}): ').strip()
                name = input('Animal name: ').strip()
                print(center.add_animal(animal_type, name))

            elif choice in ('2', 'show animals', 'animals'):
                for line in center.list_animals():
                    print(line)

            elif choice in ('3', 'hire worker', 'hire'):
                worker_types = ', '.join(Worker.get_available_worker_types())
                worker_type = input(f'Worker type ({worker_types}): ').strip()
                name = input('Worker name: ').strip()
                print(center.add_worker(worker_type, name))

            elif choice in ('4', 'show workers', 'workers'):
                for line in center.list_workers():
                    print(line)

            elif choice in ('5', 'assign', 'assign worker'):
                print('\nWorkers:')
                for line in center.list_workers():
                    print(line)

                print('\nAnimals:')
                for line in center.list_animals():
                    print(line)

                worker_name = input('Worker name: ').strip()
                animal_name = input('Animal name: ').strip()
                print(center.assign_worker_to_animal(worker_name, animal_name))

            elif choice in ('6', 'feed', 'feed animal'):
                worker_name = input('Keeper name: ').strip()
                animal_name = input('Animal name: ').strip()
                print(center.feed_animal(worker_name, animal_name))

            elif choice in ('7', 'heal', 'heal animal'):
                worker_name = input('Veterinarian name: ').strip()
                animal_name = input('Animal name: ').strip()
                print(center.heal_animal(worker_name, animal_name))

            elif choice in ('8', 'release', 'release animal'):
                animal_name = input('Animal name: ').strip()
                print(center.release_animal(animal_name))

            elif choice in ('9', 'assignments', 'show assignments'):
                for line in center.show_assignments():
                    print(line)

            elif choice in ('10', 'exit', 'quit'):
                print('Goodbye!')
                break

            else:
                print('Invalid option.')

        except RescueCenterError as e:
            print(f'Error: {e}')


if __name__ == '__main__':
    from models.animal import Animal
    from models.worker import Worker
    main()