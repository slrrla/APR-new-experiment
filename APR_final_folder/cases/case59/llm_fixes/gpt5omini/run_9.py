
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

# original 3-qubit circuit (to become a gate)
base = QuantumCircuit(3)
base.crx(beta, 2, 0)

# make a controlled version of that gate (1 extra control qubit)
ctrl_gate = base.to_gate().control(1)

# create a circuit with 4 qubits (3 original + 1 extra control) and 4 classical bits
qc = QuantumCircuit(4, 4)

# append the controlled gate. qargs order: control then original gate qubits
# choose qubit 3 as the extra control, original qubits remain 2 and 0
qc.append(ctrl_gate, [3, 2, 0])

# add measurements
qc.measure_all()

# transpile, bind parameter, and run
backend = Aer.get_backend('aer_simulator')
tc = transpile(qc, backend)
bound = tc.bind_parameters({beta: 2})
job = backend.run(bound)
counts = job.result().get_counts()
print(counts)
