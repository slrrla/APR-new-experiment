from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import (AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation)
from qiskit.providers.aer import Aer, QasmSimulator
from qiskit.utils import QuantumInstance

# Use Aer for better performance
backend = Aer.get_backend('aer_simulator')
n = 3

# Create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)
problem = EstimationProblem(state_prep, [*range(n)], grover_operator=grover_op)

# Amplitude Estimation
estimator = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
result_ae = estimator.estimate(problem)
print("Amplitude Estimation result:", result_ae.estimation)

# Maximum Likelihood Amplitude Estimation
estimator_mle = MaximumLikelihoodAmplitudeEstimation(num_eval_qubits=7, quantum_instance=QuantumInstance(backend, shots=1024))
result_mle = estimator_mle.estimate(problem)
print("Maximum Likelihood Estimation result:", result_mle.estimation)