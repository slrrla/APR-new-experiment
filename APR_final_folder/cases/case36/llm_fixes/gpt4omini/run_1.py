from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with 1 qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply the X gate to the qubit
circuit.x(qubit[0])

# Instead of wait, we directly apply the RX gate
circuit.rx(3.1416, qubit[0])

# Use the statevector simulator backend
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()

# Get the state vector of the circuit
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)