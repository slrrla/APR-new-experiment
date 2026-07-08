
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator
from qiskit.utils import QuantumInstance

# backend and shot configuration
backend = QasmSimulator()
qi = QuantumInstance(backend, shots=8192, seed_simulator=123, seed_transpiler=123)

n = 3
# create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)
problem = EstimationProblem(state_prep, [*range(n)], grover_operator=grover_op)

# Correct result using amplitude estimation (example)
ae = AmplitudeEstimation(7, quantum_instance=qi)
ae_result = ae.estimate(problem)
print("AE estimate:", ae_result.estimation)

# Corrected ML-AE using an explicit QuantumInstance with many shots
mle = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=qi)
mle_result = mle.estimate(problem)
print("ML-AE estimate:", mle_result.estimation)
