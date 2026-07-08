
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

# original 3-qubit circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# convert circuit to a gate and create a 1-controlled version of that gate
base_gate = circ.to_gate()
ctrl_gate = base_gate.control(1)

# new circuit: 1 control qubit + the 3 original qubits, plus 4 classical bits for measurement
qc = QuantumCircuit(4, 4)

# append controlled gate: first index must be the new control qubit,
# then the original circuit's qubits in the same order as 'circ'
qc.append(ctrl_gate, [0, 1, 2, 3])

# measure all qubits
qc.measure(range(4), range(4))

# simulate
backend = Aer.get_backend('aer_simulator')
t_qc = transpile(qc, backend)

# bind parameter (use the Parameter object)
bound_qc = t_qc.bind_parameters({beta: 2})

job = backend.run(bound_qc)
counts = job.result().get_counts()
print(counts)
