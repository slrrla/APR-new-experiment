
from qiskit import Aer
from qiskit.utils import QuantumInstance
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation

# backend and QuantumInstance with explicit shots
backend = Aer.get_backend('qasm_simulator')
qi = QuantumInstance(backend, shots=8192, seed_simulator=123, seed_transpiler=123)

n = 3
# create state preparation operator
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# create Grover operator from problem file
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)
problem = EstimationProblem(state_prep, objective_qubits=[*range(n)], grover_operator=grover_op)

# Correct result using AE (example)
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=qi)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# Correct usage of ML-AE: specify the intended argument by name and use the shot-based QuantumInstance
mle = MaximumLikelihoodAmplitudeEstimation(num_eval_qubits=7, quantum_instance=qi)
mle_result = mle.estimate(problem)
print("ML-AE estimation:", mle_result.estimation)
