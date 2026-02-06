from dataclasses import dataclass

@dataclass
class Lever:
    mean: float
    stddev: float

@dataclass
class Environment:
    levers: list[Lever]