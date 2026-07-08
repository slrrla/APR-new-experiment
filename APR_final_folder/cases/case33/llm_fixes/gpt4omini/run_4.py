from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# Building the circuit
qc.h(q)  # Apply Hadamard gate to q[0]
qc.measure(q[0], c[0])  # Measure q[0] into c[0]
qc.x(q[0]).c_if(c, 0)  # Apply X gate conditionally based on the value of c[0]
qc.measure(q[0], c[1])  # Measure q[0] into c[1]

# Draw the circuit
qc.draw()