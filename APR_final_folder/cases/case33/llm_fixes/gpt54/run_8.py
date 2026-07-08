from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer

# Definitions
q = QuantumRegister(1, "q")
c0 = ClassicalRegister(1, "c0")  # stores first measurement
c1 = ClassicalRegister(1, "c1")  # stores second measurement
qc = QuantumCircuit(q, c0, c1)

# Build the circuit
qc.h(q[0])
qc.measure(q[0], c0[0])

# Apply X if the first measurement was 0
qc.x(q[0]).c_if(c0, 0)

qc.measure(q[0], c1[0])

# Draw the circuit
circuit_drawer(qc, output="text")