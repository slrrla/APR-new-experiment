
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import AerSimulator
from qiskit.utils import QuantumInstance

# backend + quantum instance (explicit shots)
backend = AerSimulator()
qi = QuantumInstance(backend, shots=10000)

# load oracle and ensure we use its qubit count
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
n = oracle.num_qubits

# create state preparation on the same qubit set
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# build a GroverOperator that embeds the same state-preparation (matching registers)
grover_op = GroverOperator(oracle, state_preparation=state_prep)

# construct the EstimationProblem: since grover_op already contains state-prep,
# set state_preparation=None here and give objective_qubits consistently
problem = EstimationProblem(state_preparation=None,
                            objective_qubits=list(range(n)),
                            grover_operator=grover_op)

# AmplitudeEstimation (as before)
ae = AmplitudeEstimation(7, quantum_instance=qi)
res_ae = ae.estimate(problem)
print("AE estimate:", res_ae.estimation)

# MaximumLikelihoodAmplitudeEstimation (fixed with consistent qubit layout)
mlae = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=qi)
res_mlae = mlae.estimate(problem)
print("ML-AE estimate:", res_mlae.estimation)
