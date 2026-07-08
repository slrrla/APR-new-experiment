from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

circ = QuantumCircuit(4, 4)
controlled_rx = circ.rx(beta, 0).to_gate().control(1)
circ.append(controlled_rx, [3, 2, 0])  # adjust qubit order as intended
circ.measure_all()

circ = circ.assign_parameters({beta: 2})

backend = Aer.get_backend('aer_simulator')
circ = transpile(circ, backend)
job = backend.run(circ)
counts = job.result().get_counts()

print(counts)
