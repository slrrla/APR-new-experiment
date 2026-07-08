state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)


obs = (Z ^ I) - 1j * (Y ^ I)


from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp

# Build the circuit
state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

print(state)

# Observable: (Z ⊗ I) - i (Y ⊗ I)
# In qiskit.quantum_info, Pauli labels are little-endian with respect to qubit indices:
# "IZ" means Z on qubit 0, I on qubit 1
# "IY" means Y on qubit 0, I on qubit 1
obs = SparsePauliOp.from_list([
    ("IZ", 1.0),
    ("IY", -1j),
])

# Exact expectation value from statevector
sv = Statevector.from_instruction(state)
exp_val = sv.expectation_value(obs)

print("Exact expectation value:", exp_val)

# If you want shot-based estimation, estimate Hermitian parts separately:
# Re(<O>) = <Z ⊗ I>
# Im(<O>) = -<Y ⊗ I>
z_obs = SparsePauliOp.from_list([("IZ", 1.0)])
y_obs = SparsePauliOp.from_list([("IY", 1.0)])

exp_z = sv.expectation_value(z_obs)
exp_y = sv.expectation_value(y_obs)

reconstructed = exp_z - 1j * exp_y

print("Reconstructed from Hermitian parts:", reconstructed)