import math

def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

def evaluate_route(route, instance):
    total_distance = 0
    total_risk = 0
    battery = instance.battery_capacity
    recharges = 0

    for i in range(len(route) - 1):
        u = instance.vertices[route[i]]
        v = instance.vertices[route[i + 1]]

        d = distance(u, v)
        total_distance += d
        total_risk += d * 0.1
        battery -= d

        if battery < 0:
            recharges += 1
            battery = instance.battery_capacity

    return total_distance, total_risk, recharges

def dominates(a, b):
    return all(x <= y for x, y in zip(a, b)) and any(x < y for x, y in zip(a, b))
