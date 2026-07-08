from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# State preparation: uniform superposition over all assignments
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# SAT oracle
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")

# Grover operator consistent with the oracle
grover_op = GroverOperator(oracle)

# Objective qubits must correspond to the "good" state definition
# For a SAT oracle, the oracle itself marks satisfying assignments.
# Use the intended objective qubits for the problem setup; for this
# toy example, the full register is not the right success definition.
problem = EstimationProblem(
    state_preparation=state_prep,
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