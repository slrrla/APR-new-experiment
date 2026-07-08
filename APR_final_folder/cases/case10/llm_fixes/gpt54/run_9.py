qc.p(0.24, 0)


from qiskit import QuantumCircuit

qc = QuantumCircuit(1)

# Use the modern phase gate in current Qiskit versions
qc.p(0.24, 0)

print(qc)
print(qc.decompose())


from qiskit import QuantumCircuit

qc = QuantumCircuit(1)

try:
    qc.p(0.24, 0)   # modern Qiskit
except AttributeError:
    qc.u1(0.24, 0)  # older Qiskit fallback

print(qc)
print(qc.decompose())