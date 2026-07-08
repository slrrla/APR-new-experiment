from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

beta = Parameter('θ')

circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

c1 = circ.control(1)
c1.measure_all()

backend = Aer.get_backend('aer_simulator')
c = transpile(c1, backend)

bound_circuit = c.assign_parameters({beta: 2})

job = backend.run(bound_circuit)
counts = job.result().get_counts()
print(counts)
