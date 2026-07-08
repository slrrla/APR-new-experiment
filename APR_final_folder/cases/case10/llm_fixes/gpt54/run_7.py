from qiskit import QuantumCircuit

qc = QuantumCircuit(1)

# Modern Qiskit: use phase gate p instead of deprecated u1
qc.p(0.24, 0)

# Print the circuit directly
print(qc)

# If you specifically want a decomposed form, this may remain unchanged
# because 'p' is already a standard gate.
print(qc.decompose())