from enum import Enum


class TestType(str, Enum):
    MOCK = "MOCK"
    PYQ = "PYQ"


class Difficulty(str, Enum):
    EASY = "EASY"
    MEDIUM = "MEDIUM"
    HARD = "HARD"