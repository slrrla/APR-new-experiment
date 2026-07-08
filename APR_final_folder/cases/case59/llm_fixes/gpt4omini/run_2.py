from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Create a controlled version of the circuit
circuit_with_control = circ.control(1)

# Add measurement to the control circuit
circuit_with_control.measure_all()

backend = Aer.get_backend('aer_simulator')
c = transpile(circuit_with_control, backend)

# Bind parameters correctly
circuits = c.bind_parameters({beta: 2})
job = backend.run(circuits)
counts = job.result().get_counts()

print(counts)