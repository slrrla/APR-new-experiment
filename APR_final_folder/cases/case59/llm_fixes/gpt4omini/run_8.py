from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

# Define parameter
beta = Parameter('θ')

# Create a quantum circuit with 3 qubits
circ = QuantumCircuit(3)

# Apply a controlled RX gate
circ.crx(beta, 2, 0)

# Measure all qubits
circ.measure_all()

# Get the Aer simulator backend
backend = Aer.get_backend('aer_simulator')

# Transpile the circuit for the backend
c = transpile(circ, backend)

# Bind the parameter with a specific value
circuits = c.bind_parameters({beta: 2})

# Run the simulation
job = backend.run(circuits)

# Get the results and print the counts
counts = job.result().get_counts()
print(counts)