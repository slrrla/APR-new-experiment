from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import (AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation)
from qiskit.providers.aer import QasmSimulator
from qiskit.utils import QuantumInstance

backend = QasmSimulator()
n = 3

# Create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)
problem = EstimationProblem(state_prep, [*range(n)], grover_operator=grover_op)

# Correct result
estimator = AmplitudeEstimation(7, quantum_instance=QuantumInstance(backend, shots=1024))
result = estimator.estimate(problem)
print(result.estimation)

# Correcting the MaximumLikelihoodAmplitudeEstimation
estimator_mlae = MaximumLikelihoodAmplitudeEstimation(quantum_instance=QuantumInstance(backend, shots=1024))
result_mlae = estimator_mlae.estimate(problem)
print(result_mlae.estimation)