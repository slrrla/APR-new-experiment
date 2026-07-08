from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)  # Controlled RX gate
circ.measure_all()     # Measure all qubits

# Binding parameters should be done after transpiling
backend = Aer.get_backend('aer_simulator')
circuit = transpile(circ, backend)
circuits = circuit.bind_parameters({beta: 2})
job = backend.run(circuits)
counts = job.result().get_counts()
print(counts)