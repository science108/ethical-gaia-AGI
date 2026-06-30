"""
DharmaNet — Six-layer ethical reasoning architecture.

Layers:
    1. Perception  — What is happening?
    2. Truth       — Is this accurate?
    3. Harm        — Does this cause suffering?
    4. Dharma      — Does this serve greater harmony?
    5. Collective  — How does this affect the community?
    6. Evolution   — Does this develop consciousness?
"""

from .layers import (
    PerceptionLayer,
    TruthLayer,
    HarmLayer,
    DharmaLayer,
    CollectiveLayer,
    EvolutionLayer,
)
from .dharmanet import DharmaNet

__all__ = [
    "PerceptionLayer",
    "TruthLayer",
    "HarmLayer",
    "DharmaLayer",
    "CollectiveLayer",
    "EvolutionLayer",
    "DharmaNet",
]
