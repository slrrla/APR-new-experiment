from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('theta')

circ = QuantumCircuit(3, 3)
circ.crx(beta, 2, 0)
circ.measure_all()

backend = Aer.get_backend('aer_simulator')
transpiled_circ = transpile(circ, backend)

bound_circ = transpiled_circ.assign_parameters({beta: 2})

job = backend.run(bound_circ)
counts = job.result().get_counts()
print(counts)