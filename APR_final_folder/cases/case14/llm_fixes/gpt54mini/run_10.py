from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp, Statevector

# Prepare the state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

print(state)

# Observable: (Z ^ I) - 1j * (Y ^ I)
# Qiskit Pauli labels are ordered left-to-right as qubit-1 ... qubit-0
obs = SparsePauliOp.from_list([
    ("ZI", 1.0),
    ("YI", -1.0j),
])

# Exact expectation value from the statevector
sv = Statevector.from_instruction(state)
exp_val = sv.expectation_value(obs)

print("Eval ", exp_val)


from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit_aer.primitives import Estimator

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = SparsePauliOp.from_list([
    ("ZI", 1.0),
    ("YI", -1.0j),
])

estimator = Estimator()
job = estimator.run([state], [obs])
result = job.result()

print("Shot-based estimate:", result.values[0])