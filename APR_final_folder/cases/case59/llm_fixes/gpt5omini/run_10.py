
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

# base 3-qubit circuit (targets)
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# make a controlled version of the whole 3-qubit circuit (adds 1 control)
controlled_gate = circ.to_gate().control(1)

# create a circuit with one extra control qubit (total 4 qubits)
# choose qubit 3 as the control and qubits 0,1,2 as the original targets
qc = QuantumCircuit(4)
qc.append(controlled_gate, [3, 0, 1, 2])
qc.measure_all()

backend = Aer.get_backend('aer_simulator')
qc_t = transpile(qc, backend)

# bind the parameter (use the Parameter object or qc_t.parameters)
qc_bound = qc_t.bind_parameters({beta: 2})

job = backend.run(qc_bound)
counts = job.result().get_counts()
print(counts)
