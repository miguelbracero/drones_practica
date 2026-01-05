import json
from common.model import Vertex, ProblemInstance

def load_instance(path):
    with open(path) as f:
        data = json.load(f)

    vertices = [Vertex(**v) for v in data["vertices"]]

    return ProblemInstance(
        hub=data["hub"],
        battery_capacity=data["battery_capacity"],
        vertices=vertices,
        no_fly_zones=data["no_fly_zones"]
    )
