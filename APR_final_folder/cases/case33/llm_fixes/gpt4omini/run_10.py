from qiskit import *
# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q)
qc.measure(q[0], c[0])
qc.x(q[0]).c_if(c, 0)  # Corrected line for conditional operation
qc.measure(q[0], c[1])
qc.draw()  # Use qc.draw() instead of circuit_drawer