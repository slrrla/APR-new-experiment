from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Create the Bell state circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create the circuit with ancilla qubits
c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))

# Add the gates from the Bell circuit to the main circuit
c.append(bell, [0, 1])  # Place the Bell circuit on the first two qubits

# Print the ancillas
print(c.ancillas)  # This should now show only the original ancilla qubits without duplication