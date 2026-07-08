from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit_aer.primitives import Estimator as AerEstimator

# Build the circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

print(state)

# Observable: (Z ^ I) - 1j * (Y ^ I)
# Qiskit Pauli labels are little-endian:
# "ZI" means Z on qubit 1, I on qubit 0
# "YI" means Y on qubit 1, I on qubit 0
obs = SparsePauliOp.from_list([
    ("ZI", 1.0),
    ("YI", -1.0j),
])

# Exact / estimator-based expectation value
estimator = AerEstimator()
job = estimator.run([state], [obs])
result = job.result()

print("Eval ", result.values[0])

# Shot-based estimate can be obtained by increasing shots in the estimator
shot_estimator = AerEstimator(run_options={"shots": 100000})
shot_job = shot_estimator.run([state], [obs])
shot_result = shot_job.result()

print("Qasm ", shot_result.values[0])