from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, transpile, assemble, execute

# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q)  # Apply Hadamard gate to the qubit
qc.measure(q[0], c[0])  # Measure qubit into classical bit c[0]
qc.x(q[0]).c_if(c, 1)  # Apply X gate to q[0] if c[0] == 1
qc.measure(q[0], c[1])  # Measure qubit into classical bit c[1]

# To visualize the circuit
qc.draw('mpl')