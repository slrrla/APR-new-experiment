from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile, assemble

# Define the parameter
beta = Parameter('θ')

# Create a quantum circuit with 3 qubits
circ = QuantumCircuit(3)

# Apply a controlled RX gate
circ.crx(beta, 2, 0)

# Add measurements to the original circuit
circ.measure_all()

# Choose the Aer simulator backend
backend = Aer.get_backend('aer_simulator')

# Transpile the circuit for the backend
c = transpile(circ, backend)

# Bind the parameter to a specific value
circuits = c.bind_parameters({beta: 2})

# Run the circuit on the backend
job = backend.run(circuits)

# Get the results
counts = job.result().get_counts()

# Print the counts
print(counts)