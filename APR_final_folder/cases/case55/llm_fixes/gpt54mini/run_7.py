from qiskit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import SparsePauliOp

# Hamiltonian H = 0.5 * X
hamiltonian = SparsePauliOp.from_list([("X", 0.5)])

qc = QuantumCircuit(1)
qc.append(PauliEvolutionGate(hamiltonian, time=1.0), [0])

print(qc)


from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.rx(1.0, 0)

print(qc)