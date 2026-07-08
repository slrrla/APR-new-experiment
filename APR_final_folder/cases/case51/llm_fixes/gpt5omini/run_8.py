
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator
from qiskit.utils import QuantumInstance

backend = QasmSimulator()
qi = QuantumInstance(backend, shots=10000, seed_simulator=123, seed_transpiler=123)

n = 3
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)
problem = EstimationProblem(state_prep, [*range(n)], grover_operator=grover_op)

# AmplitudeEstimation (phase-estimation-based) can still be used with backend
ae = AmplitudeEstimation(7, quantum_instance=qi)
result_ae = ae.estimate(problem)
print("AE estimation:", result_ae.estimation)

# MaximumLikelihoodAmplitudeEstimation must use QuantumInstance
mle = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=qi)
result_mle = mle.estimate(problem)
print("MLE estimation:", result_mle.estimation)
