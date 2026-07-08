from qiskit import QuantumRegister, QuantumCircuit, execute, Aer

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply X gate to the first qubit
circuit.x(qubit[0])  # Use the qubit index explicitly
# The wait operation has been removed; it's not needed in this context.
# Directly apply RX gate
circuit.rx(3.1416, qubit[0])

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)