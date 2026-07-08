state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)


from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.quantum_info import Statevector, SparsePauliOp

# Prepare the intended 2-qubit state
# Add H on qubit 0 so CZ has a nontrivial effect.
qc = QuantumCircuit(2)
qc.h(0)
qc.h(1)
qc.sdg(1)
qc.cz(0, 1)
qc.h(1)

print(qc)

# Build the observable: (Z ^ I) - 1j * (Y ^ I)
# Using quantum_info operators is more robust than deprecated opflow.
obs = SparsePauliOp(["ZI", "YI"], coeffs=[1.0, -1j])

# Exact expectation from statevector
sv = Statevector.from_instruction(qc)
exp_val = sv.expectation_value(obs)

print("Statevector expectation:", exp_val)

# If you want a shot-based estimate, measure Hermitian parts separately:
# <ZI> and <YI>, then combine them as <ZI> - 1j<YI>.
obs_zi = SparsePauliOp(["ZI"], coeffs=[1.0])
obs_yi = SparsePauliOp(["YI"], coeffs=[1.0])

exp_zi = sv.expectation_value(obs_zi)
exp_yi = sv.expectation_value(obs_yi)

combined = exp_zi - 1j * exp_yi
print("Combined from Hermitian parts:", combined)

# Optional: exact simulator backend check
backend = Aer.get_backend("aer_simulator_statevector")
print("Backend used:", backend.name)


from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp

qc = QuantumCircuit(2)
qc.h(1)
qc.sdg(1)
qc.cz(0, 1)
qc.h(1)

print(qc)

obs = SparsePauliOp(["ZI", "YI"], coeffs=[1.0, -1j])

sv = Statevector.from_instruction(qc)
exp_val = sv.expectation_value(obs)

print("Exact expectation:", exp_val)