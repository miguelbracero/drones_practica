# drones_practica

Repositorio de práctica para experimentos y soluciones del problema de drones.

Estructura principal:
- `common/` : utilidades y modelo
- `exact_bb/` : solucionador exacto
- `geo_heuristic/` : heurística geométrica
- `metaheuristic/` : heurística meta-heurística
- `instances/` : generador y datos de instancias
- `plots/` : scripts de generación de gráficas

Requisitos (recomendado crear un virtualenv):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt  # si existe
```

Ejemplos de uso:

```bash
# ejecutar experimentos
python3 experiments/run_all.py

# generar gráficos
python3 plots/plots.py
```

Contacto: miguelbracero
