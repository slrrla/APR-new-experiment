from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Create quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
Qc = QuantumCircuit(qr, cr)

# Apply a Hadamard gate to the first qubit
Qc.h(qr[0])

# Measure the quantum bits into the classical bits
Qc.measure(qr, cr)

# Print the circuit
print('This is the initial state')
print(Qc.draw(output='mpl'))
print('')

# Optionally, execute the circuit on a simulator and print the results
backend = Aer.get_backend('qasm_simulator')
job = execute(Qc, backend, shots=1024)
result = job.result()
counts = result.get_counts(Qc)
print("Measurement results:", counts)