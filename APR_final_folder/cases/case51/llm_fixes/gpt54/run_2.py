from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# state preparation
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# oracle and Grover operator
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# estimation problem
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op
)

# Standard AE
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print(ae_result.estimation)

# MLE AE: use a valid number of evaluations / schedule
mlae = MaximumLikelihoodAmplitudeEstimation(
    evaluation_schedule=[0, 1, 2, 4, 8, 16, 32],
    quantum_instance=backend
)
mlae_result = mlae.estimate(problem)
print(mlae_result.estimation)
