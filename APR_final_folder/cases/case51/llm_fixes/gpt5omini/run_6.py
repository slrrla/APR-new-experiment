
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator
from qiskit.utils import QuantumInstance

backend = QasmSimulator()
qi = QuantumInstance(backend, shots=10000, seed_simulator=123)

n = 3
# create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# IMPORTANT: Aer QasmSimulator returns counts with qubit-0 as the least-significant bit,
# so reverse objective_qubits to match that ordering for this Qiskit release.
objective_qubits = list(reversed(range(n)))
problem = EstimationProblem(state_prep=state_prep,
                            objective_qubits=objective_qubits,
                            grover_operator=grover_op)

# Exact / QPE-based AE (works in your original code)
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=qi)
res_ae = ae.estimate(problem)
print("AE estimate:", res_ae.estimation)

# Maximum-likelihood AE (use reversed objective_qubits + QuantumInstance)
mle = MaximumLikelihoodAmplitudeEstimation(max_evals=7, quantum_instance=qi)
res_mle = mle.estimate(problem)
print("MLE-AE estimate:", res_mle.estimation)
