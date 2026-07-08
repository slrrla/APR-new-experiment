from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer

# Definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# Building the circuit
qc.h(q[0])  # Apply Hadamard gate to |0>
qc.measure(q[0], c[0])  # Measure q[0] into c[0]
qc.x(q[0]).c_if(c, 0)  # Apply X to q[0] if c[0] == 0
qc.measure(q[0], c[1])  # Measure q[0] into c[1]

# To visualize the circuit
qc.draw('mpl')  # Use 'mpl' for a more visual representation