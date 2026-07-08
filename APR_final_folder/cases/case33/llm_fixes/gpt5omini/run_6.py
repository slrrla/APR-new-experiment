
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer  # optional; qc.draw('text') also works

q = QuantumRegister(1, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)

# apply H to the qubit
qc.h(q[0])

# measure into the first classical bit
qc.measure(q[0], c[0])

# apply X conditioned on classical bit c[0] == 0
qc.x(q[0]).c_if(c[0], 0)

# measure into the second classical bit
qc.measure(q[0], c[1])

# draw (text drawing shown here)
print(qc.draw(output='text'))
