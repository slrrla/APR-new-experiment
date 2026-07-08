from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)
circ.measure_all()

backend = Aer.get_backend('aer_simulator')

# Bind parameter before running
bound_circ = circ.assign_parameters({beta: 2})

# Transpile after binding
tcirc = transpile(bound_circ, backend)

job = backend.run(tcirc)
counts = job.result().get_counts()
print(counts)
