from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

# Prepare |+++> = |+> ⊗ |+> ⊗ |+>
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

plus = np.array([1, 1]) / np.sqrt(2)
state = np.kron(np.kron(plus, plus), plus)

circ = QuantumCircuit(3)
circ.initialize(state, [0, 1, 2])
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)