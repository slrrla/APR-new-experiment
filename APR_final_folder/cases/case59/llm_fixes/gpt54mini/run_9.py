from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

beta = Parameter('θ')

circ = QuantumCircuit(3, 3)
circ.crx(beta, 2, 0)
circ.measure(range(3), range(3))

backend = AerSimulator()

# Bind parameters before execution
bound_circ = circ.assign_parameters({beta: 2})

# Transpile for the backend and run
compiled = transpile(bound_circ, backend)
job = backend.run(compiled)
counts = job.result().get_counts()

print(counts)