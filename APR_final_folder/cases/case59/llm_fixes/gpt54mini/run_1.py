from qiskit.circuit import Parameter, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

theta = Parameter("θ")

circ = QuantumCircuit(3)
circ.crx(theta, 2, 0)
circ.measure_all()

backend = Aer.get_backend("aer_simulator")

bound_circ = circ.assign_parameters({theta: 2})
t_circ = transpile(bound_circ, backend)

job = backend.run(t_circ)
result = job.result()
counts = result.get_counts()

print(counts)
