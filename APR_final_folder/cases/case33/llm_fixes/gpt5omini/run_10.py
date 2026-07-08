
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

q = QuantumRegister(1, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)

qc.h(q[0])
qc.measure(q[0], c[0])

# Apply X to q[0] conditioned on classical bit c[0] being 0
qc.x(q[0]).c_if(c[0], 0)

qc.measure(q[0], c[1])

print(qc.draw())  # or qc.draw(output='text') if you prefer explicit output
