import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

desired_vector = [0, 0.5, 0, 0.5, 0, 0.5, 0, 0.5]
qc = QuantumCircuit(3)
qc.initialize(desired_vector)

backend = AerSimulator()
qc_transpiled = transpile(qc, backend)
# BUG: inverse() fails because initialize() adds a non-reversible reset
inverse_qc = qc_transpiled.inverse()
