from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')

# Build circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)
circ.measure_all()

# Bind parameter
circ = circ.assign_parameters({beta: 2})

# Transpile and run
backend = Aer.get_backend('aer_simulator')
tcirc = transpile(circ, backend)
job = backend.run(tcirc)
counts = job.result().get_counts()

print(counts)