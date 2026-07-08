from qiskit import QuantumCircuit

# Create the main quantum circuit
qc = QuantumCircuit(3)

# Create the inner-level circuit
inner_level = QuantumCircuit(2)
inner_level.x(0)  # Apply an X gate to the first qubit

# Create the outer-level circuit
outer_level = QuantumCircuit(2)
outer_level.append(inner_level.to_gate(), [0, 1])  # Convert inner_level to a gate and append

# Append the controlled version of the outer-level circuit
qc.append(outer_level.control(), [0, 1])  # Control on qubits 0 and 1
qc.measure_all()  # Optional: Add measurement for the output

# Display the circuit
print(qc)