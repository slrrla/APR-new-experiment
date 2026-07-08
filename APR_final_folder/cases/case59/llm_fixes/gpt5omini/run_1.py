
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')
orig = QuantumCircuit(3)
orig.crx(beta, 2, 0)

# create a controlled gate from the 3-qubit circuit (adds 1 control qubit)
controlled_gate = orig.to_gate().control(1)

# build a new circuit with one extra qubit and matching classical bits
qc = QuantumCircuit(4, 4)
# when controlled_gate has 4 qubits (1 control + 3 original), supply 4 qubit wires
# order: [control, original_qubit0, original_qubit1, original_qubit2]
qc.append(controlled_gate, qargs=[0, 1, 2, 3])

qc.measure_all()

# bind parameter (bind before transpile is safer)
qc_bound = qc.bind_parameters({beta: 2})

backend = Aer.get_backend('aer_simulator')
qc_transpiled = transpile(qc_bound, backend)
job = backend.run(qc_transpiled)
counts = job.result().get_counts()
print(counts)
