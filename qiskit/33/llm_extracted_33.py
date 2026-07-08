from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile, assemble, Aer, execute

# Definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# Building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])
qc.x(q[0]).c_if(c, 1)  # Apply X gate on q[0] if c[0] is 1
qc.measure(q[0], c[1])

# Drawing the circuit
qc.draw('mpl')