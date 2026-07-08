from qiskit import QuantumCircuit, Aer, transpile, assemble, execute

# Create a Quantum Circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Add a measure operation
qc.measure(0, 0)

# Export the circuit to QASM format
print(qc.qasm())