
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

# base 3-qubit circuit that contains a CRX (uses qubits 0..2)
base = QuantumCircuit(3)
base.crx(beta, 2, 0)

# convert circuit to a gate, then add one extra control -> 4-qubit gate
base_gate = base.to_gate(label='base')
controlled_gate = base_gate.control(1, label='controlled_base')

# create a new circuit with 4 qubits (1 extra control) and 4 classical bits
qc = QuantumCircuit(4, 4)

# Append the controlled gate. qargs layout: [new_control, base_q0, base_q1, base_q2]
qc.append(controlled_gate, qargs=[3, 0, 1, 2])

# Add measurements
qc.measure_all()

# Bind the parameter (you can bind before or after transpile)
bound_qc = qc.bind_parameters({beta: 2.0})

backend = Aer.get_backend('aer_simulator')
transpiled = transpile(bound_qc, backend)
job = backend.run(transpiled)
counts = job.result().get_counts()
print(counts)
