from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# State preparation
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle and Grover operator
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# Explicitly define the objective qubit(s)
# For a 3-qubit SAT example, choose the qubit that encodes the "good" state
objective_qubits = [0]

problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=objective_qubits,
    grover_operator=grover_op
)

# Standard AE
ae = AmplitudeEstimation(7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# Maximum-likelihood AE
mlae = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=backend)
mlae_result = mlae.estimate(problem)
print("MLAE estimation:", mlae_result.estimation)