from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.quantum_info import SparsePauliOp
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.opflow import X, Z

time = 11.0
t = Parameter('t')

# Define the Hamiltonian as a SparsePauliOp
H = SparsePauliOp.from_list([
    ("XXX", 1.0),
    ("ZZZ", 1.0),
])

# Parameterized evolution circuit
qc = QuantumCircuit(3)
qc.append(PauliEvolutionGate(H, time=t), [0, 1, 2])

# Bind the parameter
qc_t = qc.assign_parameters({t: time})

print(qc)
print(qc_t)
