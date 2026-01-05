import math

def hypervolume(pareto, ref=(10000, 10000)):
    hv = 0
    for d, r, _ in pareto:
        hv += max(0, ref[0] - d) * max(0, ref[1] - r)
    return hv

def diversity(pareto):
    if len(pareto) < 2:
        return 0
    dist = 0
    for i in range(len(pareto)):
        for j in range(i+1, len(pareto)):
            a, b = pareto[i], pareto[j]
            dist += math.hypot(a[0] - b[0], a[1] - b[1])
    return dist / (len(pareto) * (len(pareto) - 1) / 2)
