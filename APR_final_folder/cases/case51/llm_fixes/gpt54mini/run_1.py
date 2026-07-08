from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# State preparation: uniform superposition
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle for the SAT instance
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")

# Grover operator built from the oracle
grover_op = GroverOperator(oracle)

# Explicitly define the objective qubits
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op
)

# Amplitude Estimation
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print(ae_result.estimation)

# Maximum Likelihood Amplitude Estimation
mlae = MaximumLikelihoodAmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
mlae_result = mlae.estimate(problem)
print(mlae_result.estimation)
