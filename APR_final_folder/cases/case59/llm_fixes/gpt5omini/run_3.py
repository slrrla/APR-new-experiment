
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit.circuit.library import CRXGate
from qiskit import Aer, transpile

# parameter
beta = Parameter('θ')

# create a CRX gate (control + target) and add one more control to it:
# CRXGate(beta) is a 2-qubit gate (control, target). .control(1) makes it a 3-qubit gate
doubly_controlled_crx = CRXGate(beta).control(1)  # now a 3-qubit ControlledGate

# build a real QuantumCircuit with 3 qubits and 3 classical bits
qc = QuantumCircuit(3, 3)

# append the 3-qubit controlled-CRX gate onto the circuit
# qubit ordering: [extra_control, original_control, target] (choose mapping you need)
qc.append(doubly_controlled_crx, [2, 1, 0])

# add measurements
qc.measure_all()

# bind the parameter on the circuit (bind before or after transpile is OK; here we bind before)
qc_bound = qc.bind_parameters({beta: 2.0})

# get simulator backend and transpile
backend = Aer.get_backend('aer_simulator')
transpiled = transpile(qc_bound, backend)

# run and get counts
job = backend.run(transpiled, shots=1024)
counts = job.result().get_counts()
print(counts)
