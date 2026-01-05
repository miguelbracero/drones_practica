import json
import random
import os

def generate_instance(n, fname):
    vertices = []
    for i in range(n):
        vertices.append({
            "id": i,
            "x": random.uniform(0, 100),
            "y": random.uniform(0, 100),
            "recharge": random.random() < 0.3
        })

    no_fly = []
    for _ in range(3):
        cx, cy = random.uniform(20, 80), random.uniform(20, 80)
        size = random.uniform(5, 15)
        no_fly.append([
            [cx - size, cy - size],
            [cx + size, cy - size],
            [cx + size, cy + size],
            [cx - size, cy + size]
        ])

    data = {
        "hub": 0,
        "battery_capacity": 150,
        "vertices": vertices,
        "no_fly_zones": no_fly
    }

    # Asegurarse de guardar el archivo en la carpeta 'instances'
    os.makedirs(os.path.dirname(fname), exist_ok=True)
    with open(fname, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Instancia {fname} creada ✅")

if __name__ == "__main__":
    for n in [10, 15, 20, 25]:
        # forzar que el path esté dentro de 'instances'
        generate_instance(n, os.path.join("instances", f"n{n}.json"))
