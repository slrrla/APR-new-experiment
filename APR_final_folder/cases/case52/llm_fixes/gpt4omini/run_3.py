from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Create the Bell state circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create a main circuit with ancilla qubits
qr = QuantumRegister(2)
cr = ClassicalRegister(2)
ar = AncillaRegister(2)
c = QuantumCircuit(qr, cr, ar)

# Append the Bell circuit to the main circuit without duplicating ancillas
c.append(bell, [qr[0], qr[1]])

# Check ancillas
print(c.ancillas)  # Output should show only the original ancilla qubits