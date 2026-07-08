from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

beta = Parameter('θ')

circ = QuantumCircuit(3, 3)
circ.crx(beta, 2, 0)
circ.measure_all()

backend = Aer.get_backend('aer_simulator')

# Bind parameter before or after transpilation; binding first is clearer here
bound_circ = circ.assign_parameters({beta: 2}, inplace=False)

transpiled_circ = transpile(bound_circ, backend)
job = backend.run(transpiled_circ)
counts = job.result().get_counts()

print(counts)