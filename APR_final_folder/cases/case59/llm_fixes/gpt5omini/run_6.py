
from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)
c1 = circ.control(1)
c1.measure_all()
backend = Aer.get_backend('aer_simulator')
c = transpile(c1, backend)

# Bind using the original Parameter object (do NOT index c.parameters)
bound_circ = c.bind_parameters({beta: 2})

job = backend.run(bound_circ)
counts = job.result().get_counts()
print(counts)
