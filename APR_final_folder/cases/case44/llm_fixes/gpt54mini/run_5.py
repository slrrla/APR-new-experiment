from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp, Statevector

# Prepare the state
qc = QuantumCircuit(2)
qc.h(1)
qc.sdg(1)
qc.cz(0, 1)
qc.h(1)

print(qc)

# Define observable
obs = SparsePauliOp.from_list([
    ("ZI", 1.0),
    ("YI", -1.0j),
])

# Exact expectation value
sv = Statevector.from_instruction(qc)
exact = sv.expectation_value(obs)

print("Exact:", exact)
