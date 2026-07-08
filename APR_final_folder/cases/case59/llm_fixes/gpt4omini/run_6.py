from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

# Define the parameter
beta = Parameter('θ')

# Create the quantum circuit
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Transpile the circuit
backend = Aer.get_backend('aer_simulator')
circ.measure_all()  # Measurement should be applied to the original circuit
c = transpile(circ, backend)

# Bind the parameters
bound_circuit = c.bind_parameters({beta: 2})

# Run the circuit
job = backend.run(bound_circuit)
counts = job.result().get_counts()
print(counts)