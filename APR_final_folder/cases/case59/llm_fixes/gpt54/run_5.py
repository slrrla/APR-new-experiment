from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

beta = Parameter('θ')

circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

c1 = circ.control(1)
c1.measure_all()

backend = Aer.get_backend('aer_simulator')

# Bind parameters on the circuit that will actually be executed
bound_circuit = c1.assign_parameters({beta: 2})

# Then transpile the bound circuit
compiled = transpile(bound_circuit, backend)

job = backend.run(compiled)
counts = job.result().get_counts()
print(counts)
