from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# Building the circuit
qc.h(q)  # Apply Hadamard gate
qc.measure(q[0], c[0])  # Measure q[0] into c[0]
qc.x(q[0]).c_if(c, 1)  # Apply X gate on q[0] if c[0] == 1
qc.measure(q[0], c[1])  # Measure q[0] into c[1]

# Draw the circuit
print(qc.draw())