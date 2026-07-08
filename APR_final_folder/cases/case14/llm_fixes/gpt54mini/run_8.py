from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp, Statevector

# Prepare the state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

print(state)

# Observable: (Z ⊗ I) - i (Y ⊗ I)
# Qiskit Pauli ordering is little-endian, so "ZI" means Z on qubit 1, I on qubit 0.
obs = SparsePauliOp.from_list([
    ("ZI", 1.0),
    ("YI", -1.0j),
])

# Exact expectation value using statevector
sv = Statevector.from_instruction(state)
exact_expval = sv.expectation_value(obs)

print("Exact expectation value:", exact_expval)

# If you want a shot-based estimate, sample from the statevector probabilities
# (simple demonstration; for production use, prefer Estimator / primitives)
from qiskit_aer import AerSimulator
from qiskit import transpile

backend = AerSimulator()
qc_meas = state.copy()
qc_meas.save_statevector()

# For expectation estimation via shots, use measurements in Pauli bases.
# Here we show only the exact value replacement because OpFlow's CircuitSampler
# is not available in modern Qiskit.