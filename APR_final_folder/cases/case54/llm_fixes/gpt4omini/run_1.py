from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

# Correctly initialize to a uniform superposition state |+++⟩
circ = QuantumCircuit(3)
circ.initialize([1/2**0.5, 1/2**0.5, 1/2**0.5, 1/2**0.5, 0, 0, 0, 0])
circ.save_statevector()
sv = sim.run(circ).result().get_statevector(circ)

print(sv)