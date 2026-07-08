from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

# Prepare |+>⊗3 using Hadamard gates
circ = QuantumCircuit(3)
circ.h([0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)


from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
import numpy as np

sim = AerSimulator(method='statevector')

plus3 = np.ones(8) / np.sqrt(8)

circ = QuantumCircuit(3)
circ.initialize(plus3, [0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)