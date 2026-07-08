
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer  # or use qc.draw()

# definitions
q = QuantumRegister(1, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])
qc.x(q[0]).c_if(c[0], 0)   # use c_if, not c[0]_if
qc.measure(q[0], c[1])

# draw
circuit_drawer(qc)  # or qc.draw(output='text')
