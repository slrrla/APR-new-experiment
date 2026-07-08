from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate to the qubit
circuit.x(qubit)

# Instead of using wait, we can proceed directly to the next operation
# Perform an RX rotation
circuit.rx(3.1416, qubit)

# Set the backend for simulation
backend = Aer.get_backend('statevector_simulator')

# Execute the circuit
job = execute(circuit, backend)
result = job.result()

# Get the output statevector
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)