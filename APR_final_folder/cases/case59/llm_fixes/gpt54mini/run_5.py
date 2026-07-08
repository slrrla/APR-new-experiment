from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

beta = Parameter('θ')

circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)
circ.measure_all()

backend = Aer.get_backend('aer_simulator')

# Bind the parameter on the circuit that will actually be executed
bound_circ = circ.assign_parameters({beta: 2})

# Transpile the bound circuit for the backend
compiled_circ = transpile(bound_circ, backend)

job = backend.run(compiled_circ)
counts = job.result().get_counts()
print(counts)
