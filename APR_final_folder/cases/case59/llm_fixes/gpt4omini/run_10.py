from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)
circ.measure_all()  # Add measurement to the original circuit
backend = Aer.get_backend('aer_simulator')
c = transpile(circ, backend)  # Transpile the original circuit
circuits = c.bind_parameters({beta: 2})  # Bind the parameter correctly
job = backend.run(circuits)
counts = job.result().get_counts()
print(counts)