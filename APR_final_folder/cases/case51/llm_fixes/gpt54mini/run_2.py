from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit_algorithms import EstimationProblem, AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit_aer import AerSimulator

backend = AerSimulator()
n = 3

# State preparation
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle and Grover operator
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# Objective qubits: specify the qubits that define the good subspace
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=[0, 1, 2],
    grover_operator=grover_op
)

# Amplitude Estimation
ae = AmplitudeEstimation(num_eval_qubits=7)
ae_result = ae.estimate(problem, backend=backend)
print(ae_result.estimation)

# Maximum Likelihood Amplitude Estimation
mlae = MaximumLikelihoodAmplitudeEstimation(num_eval_qubits=7)
mlae_result = mlae.estimate(problem, backend=backend)
print(mlae_result.estimation)
