from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp

# Prepare the state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Observable: (Z ⊗ I) - i (Y ⊗ I)
obs = SparsePauliOp.from_list([
    ("ZI", 1.0),
    ("YI", -1.0j),
])

# Exact expectation value from the statevector
sv = Statevector.from_instruction(state)
exact_expval = sv.expectation_value(obs)

print("Exact expectation value:", exact_expval)

# If you want a shot-based estimate, sample from the statevector
# (or use Aer primitives in newer workflows)
backend = None  # placeholder; not needed for exact evaluation


from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit_aer.primitives import Estimator as AerEstimator

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = SparsePauliOp.from_list([
    ("ZI", 1.0),
    ("YI", -1.0j),
])

estimator = AerEstimator(run_options={"shots": 100000})
job = estimator.run([state], [obs])
result = job.result()

print("Estimated expectation value:", result.values[0])