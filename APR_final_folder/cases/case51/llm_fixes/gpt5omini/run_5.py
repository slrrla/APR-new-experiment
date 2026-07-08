
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator
from qiskit.utils import QuantumInstance

# simulator backend and QuantumInstance with explicit shots
backend = QasmSimulator()
qi = QuantumInstance(backend, shots=8192, seed_simulator=123, seed_transpiler=123)

n = 3

# create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# create Grover operator from problem file (ensure the DIMACS file matches variable count)
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# define estimation problem
problem = EstimationProblem(state_prep, objective_qubits=[*range(n)], grover_operator=grover_op)

# Amplitude estimation (using the same QuantumInstance)
ae = AmplitudeEstimation(7, quantum_instance=qi)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# Maximum likelihood amplitude estimation (now with QuantumInstance)
mle = MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=qi)
mle_result = mle.estimate(problem)
print("ML-AE estimation:", mle_result.estimation)
