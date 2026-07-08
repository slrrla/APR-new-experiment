from qiskit.circuit import Parameter, QuantumCircuit
from qiskit import Aer, transpile, execute

beta = Parameter('θ')
circ = QuantumCircuit(3)
circ.crx(beta, 2, 0)  # Create a CRX gate between qubits 2 and 0
circ.measure_all()     # Measure all qubits

# Create a controlled version of the circuit
c1 = circ.control(1)   # Create a controlled version with one control qubit

# Use the Aer simulator
backend = Aer.get_backend('aer_simulator')

# Transpile the controlled circuit
c_transpiled = transpile(c1, backend)

# Bind the parameters and execute the circuit
bound_circuit = c_transpiled.bind_parameters({beta: 2})
job = execute(bound_circuit, backend)
counts = job.result().get_counts()
print(counts)