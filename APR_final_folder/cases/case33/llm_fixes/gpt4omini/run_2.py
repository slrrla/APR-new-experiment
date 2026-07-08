from qiskit import *
# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q)
qc.measure(q[0], c[0])
qc.x(q[0]).c_if(c, 1)  # Apply X gate if c[0] == 1
qc.measure(q[0], c[1])
qc.draw()  # Changed from circuit_drawer to draw