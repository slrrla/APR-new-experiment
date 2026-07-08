AmplitudeEstimation(7, quantum_instance=backend)


MaximumLikelihoodAmplitudeEstimation(7, quantum_instance=backend)


from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.algorithms import (
    AmplitudeEstimation,
    MaximumLikelihoodAmplitudeEstimation,
)
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# State preparation
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# Oracle / Grover operator
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# Good-state objective qubits
problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op,
)

# Canonical AE: first argument = number of evaluation qubits
ae = AmplitudeEstimation(
    num_eval_qubits=7,
    quantum_instance=backend,
)
ae_result = ae.estimate(problem)
print("AE estimation:", ae_result.estimation)

# MLAE: first argument = number of oracle circuits / schedule size,
# not number of evaluation qubits.
# Use an appropriate MLAE configuration explicitly.
mlae = MaximumLikelihoodAmplitudeEstimation(
    num_oracle_circuits=7,
    quantum_instance=backend,
)
mlae_result = mlae.estimate(problem)
print("MLAE estimation:", mlae_result.estimation)


from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem, MaximumLikelihoodAmplitudeEstimation
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

state_prep = QuantumCircuit(n)
state_prep.h(range(n))

oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

problem = EstimationProblem(
    state_preparation=state_prep,
    objective_qubits=list(range(n)),
    grover_operator=grover_op,
)

# Explicit Grover-power schedule for MLAE
mlae = MaximumLikelihoodAmplitudeEstimation(
    evaluation_schedule=[0, 1, 2, 4, 8, 16, 32],
    quantum_instance=backend,
)

result = mlae.estimate(problem)
print("MLAE estimation:", result.estimation)