from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.quantum_info import Statevector, SparsePauliOp
from qiskit.primitives import StatevectorEstimator, BackendEstimatorV2

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Exact result from statevector
psi = Statevector.from_instruction(state)
z_i = SparsePauliOp(["ZI"], coeffs=[1.0])
y_i = SparsePauliOp(["YI"], coeffs=[1.0])

exact_z = psi.expectation_value(z_i)
exact_y = psi.expectation_value(y_i)
exact_exp_val = exact_z - 1j * exact_y

print("Exact:", exact_exp_val)

# Shot-based estimation: measure Hermitian parts separately
backend = Aer.get_backend("aer_simulator")
estimator = BackendEstimatorV2(backend=backend)

job_z = estimator.run([(state, z_i)], shots=100000)
job_y = estimator.run([(state, y_i)], shots=100000)

sampled_z = job_z.result()[0].data.evs
sampled_y = job_y.result()[0].data.evs
sampled_exp_val = sampled_z - 1j * sampled_y

print("Sampled:", sampled_exp_val)
