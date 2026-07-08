from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])
# apply X conditioned on the measured classical bit c[0] being 0
qc.x(q[0]).c_if(c[0], 0)
qc.measure(q[0], c[1])

# draw the circuit (preferred API)
print(qc.draw())
