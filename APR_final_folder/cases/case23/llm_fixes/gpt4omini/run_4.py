from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
Qc = QuantumCircuit(qr, cr)

# Apply a Hadamard gate to the first qubit
Qc.h(qr[0])

# Apply a CNOT gate, with the first qubit as control and the second as target
Qc.cx(qr[0], qr[1])

# Measure the qubits
Qc.measure(qr, cr)

# Print the initial state of the circuit
print('This is the initial state')
print(Qc.draw(output='mpl'))
print('')

# Execute the circuit on a simulator
backend = Aer.get_backend('qasm_simulator')
job = execute(Qc, backend, shots=1024)
result = job.result()
counts = result.get_counts(Qc)

print('Measurement results:', counts)