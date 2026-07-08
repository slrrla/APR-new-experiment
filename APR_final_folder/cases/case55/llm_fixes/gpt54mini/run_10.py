from qiskit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import SparsePauliOp

# Build the operator explicitly as a Pauli operator
operator = SparsePauliOp.from_list([("X", 0.5)])

# Create a circuit and append the evolution gate
qc = QuantumCircuit(1)
qc.append(PauliEvolutionGate(operator, time=1.0), [0])

# If you need an instruction object:
instruction = qc.to_instruction()
print(instruction)