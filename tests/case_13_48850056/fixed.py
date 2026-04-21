from qiskit import QuantumCircuit
import math

qc = QuantumCircuit(1)
qc.u(math.pi, 0, 0, 0)  # modern replacement for u3
qc.measure_all()

print(qc)
