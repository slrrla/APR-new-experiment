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

# define the estimation problem
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op,
)

# Standard amplitude estimation: number of evaluation qubits
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print(ae_result.estimation)

# Maximum likelihood amplitude estimation:
# evaluation schedule parameter, not number of evaluation qubits
mlae = MaximumLikelihoodAmplitudeEstimation(
    evaluation_schedule=range(8),
    quantum_instance=backend,
)
mlae_result = mlae.estimate(problem)
print(mlae_result.estimation)
