import time
import json
from exact_bb.solver import branch_and_bound
from geo_heuristic.solver import greedy_visible
from metaheuristic.solver import simulated_annealing
from common.loader import load_instance

ALGS = {
    #"bb": branch_and_bound,
    "geo": lambda inst: [greedy_visible(inst)[1]],
    "sa": simulated_annealing
}

def run_instance(path):
    inst = load_instance(path)
    results = {}

    for name, alg in ALGS.items():
        times = []
        sols = []
        for _ in range(5):
            t0 = time.perf_counter()
            out = alg(inst)
            t1 = time.perf_counter()
            times.append(t1 - t0)
            sols.extend(out if isinstance(out, list) else [out])
        results[name] = {
            "time_avg": sum(times) / 5,
            "solutions": sols
        }
    return results

if __name__ == "__main__":
    all_results = {}
    for n in [10, 15, 20, 25]:
        all_results[n] = run_instance(f"instances/n{n}.json")

    with open("results.json", "w") as f:
        json.dump(all_results, f, indent=2)
