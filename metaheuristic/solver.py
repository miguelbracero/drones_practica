import random
import math
from common.evaluate import evaluate_route, dominates

def neighbor(route):
    a, b = random.sample(range(1, len(route)-1), 2)
    route[a], route[b] = route[b], route[a]
    return route

def simulated_annealing(instance, iters=5000, T0=100):
    hub = instance.hub
    nodes = [v.id for v in instance.vertices if v.id != hub]

    current = [hub] + random.sample(nodes, len(nodes)) + [hub]
    current_cost = evaluate_route(current, instance)

    pareto = [current_cost]
    T = T0

    for _ in range(iters):
        cand = current.copy()
        neighbor(cand)
        cand_cost = evaluate_route(cand, instance)

        if dominates(cand_cost, current_cost):
            accept = True
        else:
            delta = sum(cand_cost) - sum(current_cost)
            accept = random.random() < math.exp(-delta / T)

        if accept:
            current, current_cost = cand, cand_cost

            dominated = False
            for p in pareto:
                if dominates(p, cand_cost):
                    dominated = True
                    break

            if not dominated:
                pareto = [p for p in pareto if not dominates(cand_cost, p)]
                pareto.append(cand_cost)

        T *= 0.995

    return pareto
