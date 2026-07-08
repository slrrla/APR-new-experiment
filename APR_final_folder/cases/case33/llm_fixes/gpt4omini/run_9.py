from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# Building the circuit
qc.h(q[0])  # Apply Hadamard to the first qubit
qc.measure(q[0], c[0])  # Measure the first qubit into the first classical bit
qc.x(q[0]).c_if(c, 0)  # Apply X gate to the first qubit if c[0] == 0
qc.measure(q[0], c[1])  # Measure the first qubit into the second classical bit

# Visualize the circuit
print(qc.draw())