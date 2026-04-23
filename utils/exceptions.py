# utils/exceptions.py

class RescueCenterError(Exception):
    pass


class AnimalNotFoundError(RescueCenterError):
    pass


class WorkerNotFoundError(RescueCenterError):
    pass


class AnimalAlreadyExistsError(RescueCenterError):
    pass


class WorkerAlreadyExistsError(RescueCenterError):
    pass


class InvalidAnimalTypeError(RescueCenterError):
    pass


class InvalidWorkerTypeError(RescueCenterError):
    pass


class AssignmentError(RescueCenterError):
    pass


class ActionError(RescueCenterError):
    pass

class InvalidNameError(RescueCenterError):
    pass