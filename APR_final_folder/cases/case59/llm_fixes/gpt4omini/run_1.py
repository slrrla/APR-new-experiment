from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile, execute

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)

# Create a controlled version and measure
circuit = circ.control(1)
circuit.measure_all()

# Set up the backend and transpile the circuit
backend = Aer.get_backend('aer_simulator')
transpiled_circuit = transpile(circuit, backend)

# Bind parameters
bound_circuit = transpiled_circuit.bind_parameters({beta: 2})

# Execute the circuit
job = execute(bound_circuit, backend)
counts = job.result().get_counts()
print(counts)