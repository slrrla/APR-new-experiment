from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit_aer.primitives import Estimator

# Build the state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

print(state)

# Observable: (Z ⊗ I) - i (Y ⊗ I)
# Qiskit Pauli labels are little-endian: "ZI" means Z on qubit 1, I on qubit 0
# If you intend Z/Y on qubit 0 instead, use "IZ" / "IY".
obs = SparsePauliOp.from_list([
    ("ZI", 1.0),
    ("YI", -1.0j),
])

# Exact expectation value via Aer Estimator
estimator = Estimator()
job = estimator.run([(state, obs)])
result = job.result()

print("Expectation value:", result.values[0])