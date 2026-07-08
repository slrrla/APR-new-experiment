from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle
from qiskit.providers.aer import QasmSimulator

from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation

# Qiskit Terra 0.18.x style
backend = QasmSimulator()
n = 3

# State preparation: uniform superposition on all qubits
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle defining the "good" states
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")

# Define which qubits are objective qubits
objective_qubits = list(range(n))

# Build the estimation problem consistently
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=objective_qubits,
    grover_operator=None,   # let Qiskit construct it consistently
)

# Standard amplitude estimation
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print("AE estimate:", ae_result.estimation)

# Maximum-likelihood amplitude estimation
mlae = MaximumLikelihoodAmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
mlae_result = mlae.estimate(problem)
print("MLAE estimate:", mlae_result.estimation)


from qiskit.circuit.library import GroverOperator

oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=objective_qubits,
    grover_operator=grover_op,
)