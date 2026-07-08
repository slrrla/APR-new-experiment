from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator

backend = QasmSimulator()
n = 3

# state preparation
state_prep = QuantumCircuit(n)
state_prep.h(range(n))

# oracle and Grover operator
oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")
grover_op = GroverOperator(oracle)

# define good states explicitly if needed
def is_good_state(bitstring):
    qc = QuantumCircuit(n)
    # Placeholder: implement the intended acceptance condition for the oracle
    # or use a direct bitstring predicate matching the satisfying assignments.
    # The key fix is that the good-state definition must match the oracle.
    raise NotImplementedError

problem = EstimationProblem(
    state_preparation=state_prep,
    grover_operator=grover_op,
    objective_qubits=list(range(n)),
    # is_good_state=is_good_state
)

# canonical AE: number of evaluation qubits
ae = AmplitudeEstimation(num_eval_qubits=7, quantum_instance=backend)
ae_result = ae.estimate(problem)
print(ae_result.estimation)

# MLAE: schedule parameter, not "num_eval_qubits"
mlae = MaximumLikelihoodAmplitudeEstimation(
    evaluation_schedule=range(8),
    quantum_instance=backend
)
mlae_result = mlae.estimate(problem)
print(mlae_result.estimation)
