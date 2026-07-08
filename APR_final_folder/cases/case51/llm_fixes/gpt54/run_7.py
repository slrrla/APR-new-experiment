estimator = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=backend)


from qiskit import QuantumCircuit
from qiskit.algorithms import (
    EstimationProblem,
    AmplitudeEstimation,
    MaximumLikelihoodAmplitudeEstimation,
)
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.providers.aer import QasmSimulator

# Backend with explicit shots for stable sampling
backend = QasmSimulator()
shots = 4096

n = 3

# State preparation: uniform superposition over 3 qubits
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle / Grover operator
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# Estimation problem
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op,
)

# Canonical Amplitude Estimation:
# here 7 means "7 evaluation qubits"
ae = AmplitudeEstimation(
    num_eval_qubits=7,
    quantum_instance=backend,
)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# Maximum Likelihood Amplitude Estimation:
# use an explicit evaluation schedule instead of assuming the first
# argument means the same thing as AE's num_eval_qubits.
#
# Example schedule: Grover powers [0, 1, 2, 4, 8, 16, 32]
# This gives 7 evaluation circuits.
mlae = MaximumLikelihoodAmplitudeEstimation(
    evaluation_schedule=[0, 1, 2, 4, 8, 16, 32],
    quantum_instance=backend,
)
mlae_result = mlae.estimate(problem)
print("MLAE estimation:", mlae_result.estimation)