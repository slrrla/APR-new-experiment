
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

# parameterized subcircuit acting on 3 qubits
beta = Parameter('θ')
sub = QuantumCircuit(3, name='sub')
# crx with control qubit index 2 and target index 0 in the subcircuit
sub.crx(beta, 2, 0)

# convert subcircuit to a gate and create a 1-controlled version of that gate
sub_gate = sub.to_gate()
controlled_sub_gate = sub_gate.control(1)  # now a gate acting on 4 qubits (1 extra control)

# build a new circuit with 4 qubits (one extra control) and 4 classical bits for measurement
qc = QuantumCircuit(4, 4)

# append the controlled gate. Order: [new_control_qubit, q0, q1, q2]
qc.append(controlled_sub_gate, [3, 0, 1, 2])

# measure all qubits
qc.measure_all()

# bind the parameter (use the same Parameter object `beta`)
bound_qc = qc.bind_parameters({beta: 2})

# choose backend and transpile
backend = Aer.get_backend('aer_simulator')
t_qc = transpile(bound_qc, backend)

# run and get counts
job = backend.run(t_qc)
counts = job.result().get_counts()
print(counts)
