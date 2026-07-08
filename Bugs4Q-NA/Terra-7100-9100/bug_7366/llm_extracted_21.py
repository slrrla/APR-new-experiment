from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import (AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation)
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# Modification: Use the correct configuration for the maximum likelihood estimator
problem = EstimationProblem(state_prep, [*range(n)], grover_operator=grover_op)

# Using Amplitude Estimation, this remains unchanged
estimator = AmplitudeEstimation(7, quantum_instance=backend)
result = estimator.estimate(problem)
print(result.estimation)

# Correct usage of MaximumLikelihoodAmplitudeEstimation
ml_estimator = MaximumLikelihoodAmplitudeEstimation(quantum_instance=backend)
ml_result = ml_estimator.estimate(problem)
print(ml_result.estimation)