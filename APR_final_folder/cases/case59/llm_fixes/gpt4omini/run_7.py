from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)  # Apply the CRX gate with parameter
circ.measure_all()     # Measure all qubits in the circuit

backend = Aer.get_backend('aer_simulator')

# Transpile the circuit
c = transpile(circ, backend)

# Bind the parameters
bound_circuit = c.bind_parameters({beta: 2})

# Run the circuit
job = backend.run(bound_circuit)
counts = job.result().get_counts()
print(counts)