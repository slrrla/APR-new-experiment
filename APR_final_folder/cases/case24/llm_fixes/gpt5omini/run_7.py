
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
# create registers and circuit
qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# apply Hadamard to the first qubit (use indexing, not calling)
circuit.h(qr[0])

# show the circuit (after adding gates)
# in a notebook you can use output='mpl' or default text output
circuit.draw(output='mpl')
