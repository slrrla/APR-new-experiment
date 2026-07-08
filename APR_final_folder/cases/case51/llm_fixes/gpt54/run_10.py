MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=backend)


from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# State preparation
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle and Grover operator
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# Amplitude estimation problem
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op,
)

# Canonical amplitude estimation: first arg = number of evaluation qubits
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# Maximum-likelihood amplitude estimation:
# first arg = evaluation schedule, NOT number of evaluation qubits
mlae = MaximumLikelihoodAmplitudeEstimation(
    evaluation_schedule=list(range(7)),
    quantum_instance=backend,
)
mlae_result = mlae.estimate(problem)
print("MLAE estimation:", mlae_result.estimation)