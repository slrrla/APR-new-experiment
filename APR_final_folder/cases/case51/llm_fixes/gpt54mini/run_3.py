from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit_aer import Aer

backend = Aer.get_backend("aer_simulator")
n = 3

# create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=[*range(n)],
    grover_operator=grover_op,
)

# Standard AE
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print("AE estimate:", ae_result.estimation)

# ML-AE
mlae = MaximumLikelihoodAmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
mlae_result = mlae.estimate(problem)
print("ML-AE estimate:", mlae_result.estimation)
