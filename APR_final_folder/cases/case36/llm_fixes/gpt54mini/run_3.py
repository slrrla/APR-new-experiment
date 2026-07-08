from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import numpy as np

circuit = QuantumCircuit(1)
circuit.x(0)
circuit.rx(np.pi, 0)

backend = AerSimulator(method="statevector")
qc = transpile(circuit, backend)
result = backend.run(qc).result()
state = result.get_statevector(qc)
print(state)
