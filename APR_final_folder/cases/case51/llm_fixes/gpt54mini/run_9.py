from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.utils import QuantumInstance
from qiskit.providers.aer import QasmSimulator

# Simulator wrapped correctly for legacy algorithm APIs
backend = QasmSimulator()
qi = QuantumInstance(backend, shots=8192)

n = 3

# State preparation
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle and Grover operator
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# Objective qubits: all qubits in this example
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op
)

# Standard amplitude estimation
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=qi)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# Maximum-likelihood amplitude estimation
mlae = MaximumLikelihoodAmplitudeEstimation(num_eval_qubits=7, quantum_instance=qi)
mlae_result = mlae.estimate(problem)
print("MLAE estimation:", mlae_result.estimation)