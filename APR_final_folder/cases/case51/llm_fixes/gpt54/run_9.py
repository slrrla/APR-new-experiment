from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator
import numpy as np

backend = QasmSimulator()

# Example: encode a known amplitude a = sin^2(theta) on one objective qubit
# so both AE and MLAE estimate the same quantity reliably.
a = 0.25
theta = 2 * np.arcsin(np.sqrt(a))

# State preparation A such that measuring qubit 0 in |1> has probability a
state_prep = QuantumCircuit(1)
state_prep.ry(theta, 0)

# Define estimation problem consistently via objective qubit only
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=[0]
)

# Canonical AE
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# MLAE
mlae = MaximumLikelihoodAmplitudeEstimation(
    evaluation_schedule=7,
    quantum_instance=backend
)
mlae_result = mlae.estimate(problem)
print("MLAE estimation:", mlae_result.estimation)


from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem, AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# Uniform superposition over candidate assignments
state_prep = QuantumCircuit(n + 1)  # extra ancilla for objective
state_prep.h(range(n))

# Placeholder: implement a bit-flip oracle that marks satisfying assignments
# by flipping ancilla qubit n.
# You must replace this with the actual SAT-checking logic.
oracle = QuantumCircuit(n + 1)
# ... build oracle so ancilla is flipped iff x satisfies the formula ...

A = state_prep.compose(oracle)

problem = EstimationProblem(
    state_preparation=A,
    objective_qubits=[n]
)

ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
print("AE estimation:", ae.estimate(problem).estimation)

mlae = MaximumLikelihoodAmplitudeEstimation(
    evaluation_schedule=7,
    quantum_instance=backend
)
print("MLAE estimation:", mlae.estimate(problem).estimation)