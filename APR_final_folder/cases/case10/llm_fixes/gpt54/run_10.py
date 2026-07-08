from qiskit import QuantumCircuit, transpile

qc = QuantumCircuit(1)

# Modern replacement for deprecated u1
qc.p(0.24, 0)

# Print the circuit directly
print("Original circuit:")
print(qc)

# If you want to express it in a specific basis, transpile it
tqc = transpile(qc, basis_gates=["u", "cx"])
print("\nTranspiled circuit:")
print(tqc)