from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)  # Add a controlled RX gate

# Instead of creating a controlled circuit and measuring on it,
# we add the measurement to the original circuit.
circ.measure_all()

# Bind the parameter to the value
circ = circ.bind_parameters({beta: 2})

# Use Aer simulator
backend = Aer.get_backend('aer_simulator')
circuit = transpile(circ, backend)

# Run the simulation
job = backend.run(circuit)
counts = job.result().get_counts()
print(counts)