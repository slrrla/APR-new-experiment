from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])
qc.x(q[0]).c_if(c, 0)  # Corrected conditional operation
qc.measure(q[0], c[1])

# Drawing the circuit
print(qc.draw())  # Correct way to visualize the circuit