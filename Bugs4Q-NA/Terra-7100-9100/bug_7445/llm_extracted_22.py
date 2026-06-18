from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Create the Bell circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create the main circuit with ancilla registers
c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
print(c.ancillas)  # Should show initial ancillas

# Combine the circuits without modifying the original circuit in place
c_combined = c.extend(bell)  # Use 'extend' instead of 'tensor'
print(c_combined.ancillas)  # This should show the correct count of ancillas