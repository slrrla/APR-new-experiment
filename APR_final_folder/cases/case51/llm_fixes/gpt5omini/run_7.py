
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator
from qiskit.utils import QuantumInstance

backend = QasmSimulator()
quantum_instance = QuantumInstance(backend, shots=10000)   # explicitly provide shots

n = 3
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)
problem = EstimationProblem(state_prep, [*range(n)], grover_operator=grover_op)

# AmplitudeEstimation (works)
ae = AmplitudeEstimation(7, quantum_instance=quantum_instance)
result_ae = ae.estimate(problem)
print("AE estimate:", result_ae.estimation)

# MaximumLikelihoodAmplitudeEstimation (use QuantumInstance)
mle = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=quantum_instance)
result_mle = mle.estimate(problem)
print("MLAE estimate:", result_mle.estimation)
