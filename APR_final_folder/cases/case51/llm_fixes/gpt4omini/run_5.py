from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# Create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
# Ensure that the Grover operator is compatible
grover_op = GroverOperator(oracle)

# Prepare the problem
problem = EstimationProblem(state_prep, [*range(n)], grover_operator=grover_op)

# Correct result with Amplitude Estimation
estimator = AmplitudeEstimation(7, quantum_instance=backend)
result = estimator.estimate(problem)
print(result.estimation)

# Correct result with Maximum Likelihood Amplitude Estimation
estimator_mlae = MaximumLikelihoodAmplitudeEstimation(quantum_instance=backend)
result_mlae = estimator_mlae.estimate(problem)
print(result_mlae.estimation)