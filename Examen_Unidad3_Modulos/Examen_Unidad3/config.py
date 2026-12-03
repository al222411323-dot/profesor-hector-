"""Configuracion general del sistema de distribucion."""
import os
import numpy as np
import torch

TOTAL_ENVIOS = int(os.getenv("TOTAL_ENVIOS", "1000000"))
EJECUTAR_CNN = os.getenv("EJECUTAR_CNN", "true").strip().lower() in ("1", "true", "si", "sí", "yes")
SEMILLA = 42

for carpeta in ("datos", "modelos", "resultados"):
    os.makedirs(carpeta, exist_ok=True)

np.random.seed(SEMILLA)
torch.manual_seed(SEMILLA)

VARIABLES = [
    "distancia_km",
    "peso_kg",
    "trafico",
    "preparacion_horas",
    "paquetes",
]
