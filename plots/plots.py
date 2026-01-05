import json
import matplotlib.pyplot as plt
from experiments.metrics import hypervolume, diversity

with open("results.json") as f:
    data = json.load(f)

Ns = sorted(int(n) for n in data.keys())

# Tiempo vs N
for alg in ["geo", "sa"]:
    plt.plot(Ns, [data[str(n)][alg]["time_avg"] for n in Ns], label=alg)

plt.yscale("log")
plt.xlabel("N")
plt.ylabel("Tiempo medio (s)")
plt.legend()
plt.savefig("plots/time_vs_n.png")
plt.clf()

# Hipervolumen
for alg in ["geo", "sa"]:
    plt.plot(Ns, [
        hypervolume(data[str(n)][alg]["solutions"])
        for n in Ns
    ], label=alg)

plt.xlabel("N")
plt.ylabel("Hipervolumen")
plt.legend()
plt.savefig("plots/hypervolume.png")
plt.clf()

# Diversidad
for alg in ["geo", "sa"]:
    plt.plot(Ns, [
        diversity(data[str(n)][alg]["solutions"])
        for n in Ns
    ], label=alg)

plt.xlabel("N")
plt.ylabel("Diversidad Pareto")
plt.legend()
plt.savefig("plots/diversity.png")
