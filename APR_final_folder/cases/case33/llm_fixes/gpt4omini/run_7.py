from qiskit import *
# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])  # Apply Hadamard gate to the first qubit
qc.measure(q[0], c[0])  # Measure the first qubit into the first classical bit
qc.x(q[0]).c_if(c, 0)  # Apply X gate conditionally based on the first classical bit
qc.measure(q[0], c[1])  # Measure the first qubit into the second classical bit
qc.draw()  # Use the draw method to visualize the circuit