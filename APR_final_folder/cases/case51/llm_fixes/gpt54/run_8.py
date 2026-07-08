MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=backend)


AmplitudeEstimation(7, ...)
MaximumLikelihoodAmplitudeEstimation(7, ...)


from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# State preparation A: uniform superposition over 3 qubits
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Build oracle directly to avoid external file dependency.
# Example 3-variable Boolean formula; replace with your actual SAT instance if needed.
oracle = PhaseOracle("(x0 | x1) & (~x0 | x2) & (x1 | ~x2)")

# Grover operator Q corresponding to the good-state oracle
grover_op = GroverOperator(oracle)

# Define amplitude estimation problem
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op,
)

# Canonical amplitude estimation:
# first argument = number of evaluation qubits
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# Maximum-likelihood amplitude estimation:
# first argument = number of oracle circuits / evaluation schedule size,
# NOT number of evaluation qubits
mlae = MaximumLikelihoodAmplitudeEstimation(
    num_oracle_circuits=4,
    quantum_instance=backend,
)
mlae_result = mlae.estimate(problem)
print("MLAE estimation:", mlae_result.estimation)


    from qiskit_aer import AerSimulator
    

  oracle = PhaseOracle.from_dimacs_file("path/to/3sat.dimacs")