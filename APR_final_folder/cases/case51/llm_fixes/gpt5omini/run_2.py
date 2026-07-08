
from qiskit import QuantumCircuit
from qiskit.algorithms import EstimationProblem
from qiskit.circuit.library import PhaseOracle, GroverOperator
from qiskit.algorithms import AmplitudeEstimation, MaximumLikelihoodAmplitudeEstimation
from qiskit.providers.aer import QasmSimulator
from qiskit.utils import QuantumInstance

backend = QasmSimulator()
# use a QuantumInstance with shots for sampling-based estimators
qi = QuantumInstance(backend, shots=10000)

n = 3  # number of problem (variable) qubits

# 1) Phase oracle loaded from DIMACS (acts as phase oracle on the n variable qubits)
phase_oracle = PhaseOracle.from_dimacs_file("examples/3sat.dimacs")

# 2) Build a boolean oracle that writes f(x) into an extra ancilla qubit:
#    - prepare ancilla in |+>
#    - apply the phase-oracle controlled by the ancilla
#    - apply H on ancilla to map phase -> computational basis
bool_oracle = QuantumCircuit(n + 1, name="bool_oracle")   # n variable qubits + 1 target ancilla
ancilla_idx = n
# prepare ancilla in |+>
bool_oracle.h(ancilla_idx)
# create a controlled version of the phase oracle (control = ancilla)
controlled_phase_gate = phase_oracle.to_gate().control()
# append controlled gate: control qubit first, then variable qubits
bool_oracle.append(controlled_phase_gate, [ancilla_idx] + list(range(n)))
# map the phase to the ancilla computational basis
bool_oracle.h(ancilla_idx)

# 3) state preparation now must include the ancilla qubit (left in |0> initially)
state_prep = QuantumCircuit(n + 1)
state_prep.h(range(n))  # superposition on variable qubits; ancilla remains |0>

# 4) Build Grover operator from the boolean oracle (if you want to use it)
grover_op = GroverOperator(oracle=bool_oracle)

# 5) EstimationProblem: objective_qubits must point to the ancilla where f(x) is written
problem = EstimationProblem(state_preparation=state_prep,
                            objective_qubits=[ancilla_idx],
                            grover_operator=grover_op)

# AmplitudeEstimation (QPE-style) — still OK (uses qi)
ae = AmplitudeEstimation(7, quantum_instance=qi)
res_ae = ae.estimate(problem)
print("AE estimation:", res_ae.estimation)

# MaximumLikelihoodAmplitudeEstimation (sampling-based) — now correct because oracle writes to ancilla
mle = MaximumLikelihoodAmplitudeEstimation(quantum_instance=qi)
res_mle = mle.estimate(problem)
print("MLE estimation:", res_mle.estimation)
