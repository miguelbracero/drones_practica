from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class Vertex:
    id: int
    x: float
    y: float
    recharge: bool

@dataclass
class ProblemInstance:
    hub: int
    battery_capacity: float
    vertices: List[Vertex]
    no_fly_zones: List[List[Tuple[float, float]]]
