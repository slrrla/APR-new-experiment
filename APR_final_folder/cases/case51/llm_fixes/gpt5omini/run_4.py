
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem, AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import AerSimulator
from qiskit.utils import QuantumInstance

# simulator backend and QuantumInstance (explicit shots + seeds)
backend = AerSimulator()
qi = QuantumInstance(backend, shots=8192, seed_transpiler=123, seed_simulator=123)

n = 3

# create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# create Grover operator from problem file (PhaseOracle may add ancillas internally)
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)  # keep as circuit/operator

# make sure objective_qubits point to the amplitude register (no ancillas)
problem = EstimationProblem(state_preparation=state_prep,
                            objective_qubits=list(range(n)),
                            grover_operator=grover_op)

# AmplitudeEstimation (still works)
ae = AmplitudeEstimation(7, quantum_instance=qi)
res_ae = ae.estimate(problem)
print("AE estimate:", res_ae.estimation)

# MaximumLikelihoodAmplitudeEstimation — now pass the QuantumInstance
mle = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=qi)
res_mle = mle.estimate(problem)
print("MLE estimate:", res_mle.estimation)
