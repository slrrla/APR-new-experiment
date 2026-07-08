from qiskit import *
# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q)  # Apply Hadamard gate
qc.measure(q[0], c[0])  # Measure q[0] into c[0]
qc.x(q[0]).c_if(c, 0)  # Apply X gate conditionally if c[0] is 0
qc.measure(q[0], c[1])  # Measure q[0] into c[1]
qc.draw()  # Instead of circuit_drawer