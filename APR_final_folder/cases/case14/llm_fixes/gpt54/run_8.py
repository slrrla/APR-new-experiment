state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)


from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.quantum_info import Statevector, SparsePauliOp

# Build the circuit
qc = QuantumCircuit(2)
qc.h(1)
qc.sdg(1)
qc.cz(0, 1)
qc.h(1)

print(qc)

# Exact final state
sv = Statevector.from_instruction(qc)

# Observable: (Z ^ I) - i * (Y ^ I)
# In qiskit.quantum_info, use SparsePauliOp instead of opflow.
obs = SparsePauliOp(["ZI", "YI"], coeffs=[1.0, -1.0j])

# Exact expectation value
exp_val = sv.expectation_value(obs)

print("Exact expectation value:", exp_val)

# If you want to verify the circuit behavior explicitly:
print("Final statevector:", sv)

# Optional: show that CZ had no effect because qubit 0 stayed |0>
qc_no_cz = QuantumCircuit(2)
qc_no_cz.h(1)
qc_no_cz.sdg(1)
qc_no_cz.h(1)

sv_no_cz = Statevector.from_instruction(qc_no_cz)
print("State equal with/without CZ:", sv.equiv(sv_no_cz))


from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp

qc = QuantumCircuit(2)
qc.h(0)      # put control into superposition so CZ is nontrivial
qc.h(1)
qc.sdg(1)
qc.cz(0, 1)
qc.h(1)

print(qc)

sv = Statevector.from_instruction(qc)
obs = SparsePauliOp(["ZI", "YI"], coeffs=[1.0, -1.0j])
exp_val = sv.expectation_value(obs)

print("Exact expectation value:", exp_val)


  from qiskit import QuantumCircuit
  from qiskit_aer import Aer