from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Create the Bell state circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create the main circuit with registers
c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))

# Optionally print initial ancilla qubits
print(c.ancillas)

# Create a new circuit that is the tensor product of c and bell
new_circuit = c.tensor(bell)

# Print the ancilla qubits of the new circuit
print(new_circuit.ancillas)