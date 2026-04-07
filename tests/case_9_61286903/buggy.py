from qiskit import QuantumCircuit

# BUG: c_if is classical conditioning, not quantum control
qc = QuantumCircuit(4, 4)
qc.h(0)
qc.measure(0, 0)
# This applies X to q3 only if classical bit c0 == 1 (CLASSICAL control)
qc.x(3).c_if(0, 1)
print(qc)
