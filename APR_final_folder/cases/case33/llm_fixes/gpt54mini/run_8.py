from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])
qc.x(q[0]).c_if(c, 1)  # Apply X gate to q[0] if c[0] == 1
qc.measure(q[0], c[1])

# Draw the circuit
print(qc.draw())