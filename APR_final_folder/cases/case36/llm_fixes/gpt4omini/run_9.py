from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Define the quantum register and circuit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply gates to the first qubit in the register
circuit.x(qubit[0])  # Specify the qubit index
circuit.rx(3.1416, qubit[0])  # Specify the qubit index

# Use the Aer simulator backend
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)