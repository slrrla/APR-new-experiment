from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator

# Backend
backend = QasmSimulator()

# Number of variable qubits
n = 3

# State preparation: uniform superposition
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle from DIMACS file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")

# Grover operator for the oracle
grover_op = GroverOperator(oracle)

# Define the estimation problem:
# objective_qubits should identify the qubits encoding the "good" state amplitude
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op
)

# Standard amplitude estimation
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print("AE estimate:", ae_result.estimation)

# Maximum-likelihood amplitude estimation
mlae = MaximumLikelihoodAmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
mlae_result = mlae.estimate(problem)
print("MLAE estimate:", mlae_result.estimation)