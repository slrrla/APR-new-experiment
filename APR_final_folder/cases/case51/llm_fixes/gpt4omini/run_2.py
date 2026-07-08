from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import (AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation)
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# Create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# Correctly setup the EstimationProblem
problem = EstimationProblem(state_prep=state_prep, 
                             objective_qubits=[*range(n)], 
                             grover_operator=grover_op)

# Amplitude Estimation
estimator = AmplitudeEstimation(7, quantum_instance=backend)
result = estimator.estimate(problem)
print(result.estimation)

# Maximum Likelihood Amplitude Estimation
estimator_ml = MaximumLikelihoodAmplitudeEstimation(quantum_instance=backend)
result_ml = estimator_ml.estimate(problem)
print(result_ml.estimation)