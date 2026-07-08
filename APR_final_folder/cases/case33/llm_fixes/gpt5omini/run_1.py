
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# registers and circuit
q = QuantumRegister(1, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)

# build circuit
qc.h(q[0])
qc.measure(q[0], c[0])
# apply X to q[0] conditioned on classical register c == 0
qc.x(q[0]).c_if(c, 0)
qc.measure(q[0], c[1])

# display circuit (text)
print(qc.draw(output='text'))
