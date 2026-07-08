from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Create quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
Qc = QuantumCircuit(qr, cr)

# Apply a Hadamard gate to the first qubit
Qc.h(qr[0])

# Measure the qubits
Qc.measure(qr, cr)

print('This is the initial state after applying the Hadamard gate and measurements:')
print(Qc.draw(output='mpl'))

# Optionally, run the circuit on a simulator
simulator = Aer.get_backend('qasm_simulator')
result = execute(Qc, backend=simulator, shots=1024).result()
counts = result.get_counts(Qc)
print("Measurement results:", counts)