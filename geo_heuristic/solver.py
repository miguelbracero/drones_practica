import math
from common.geometry import segment_intersects_polygon
from common.evaluate import evaluate_route

def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

def greedy_visible(instance):
    hub = instance.hub
    current = hub
    unvisited = set(v.id for v in instance.vertices if v.id != hub)
    route = [hub]

    while unvisited:
        best = None
        best_d = float("inf")

        for v in unvisited:
            a = instance.vertices[current]
            b = instance.vertices[v]

            blocked = any(
                segment_intersects_polygon(
                    (a.x, a.y), (b.x, b.y), poly
                )
                for poly in instance.no_fly_zones
            )

            if not blocked:
                d = distance(a, b)
                if d < best_d:
                    best = v
                    best_d = d

        if best is None:
            best = unvisited.pop()
        else:
            unvisited.remove(best)

        route.append(best)
        current = best

    route.append(hub)
    return route, evaluate_route(route, instance)
