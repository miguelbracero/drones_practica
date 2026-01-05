from itertools import permutations
from common.evaluate import evaluate_route, dominates

def branch_and_bound(instance):
    hub = instance.hub
    nodes = [v.id for v in instance.vertices if v.id != hub]

    pareto = []

    for perm in permutations(nodes):
        route = [hub] + list(perm) + [hub]
        cost = evaluate_route(route, instance)

        dominated = False
        for p in pareto:
            if dominates(p, cost):
                dominated = True
                break

        if not dominated:
            pareto = [p for p in pareto if not dominates(cost, p)]
            pareto.append(cost)

    return pareto
