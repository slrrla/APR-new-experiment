from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import matplotlib.pyplot as plt

qr = QuantumRegister(2)
cr = ClassicalRegister(2)

Qc = QuantumCircuit(qr, cr)

# Adding a simple operation to the circuit
Qc.h(qr[0])  # Apply a Hadamard gate to the first qubit

print('This is the initial state with a Hadamard gate applied:')
print(Qc.draw(output='mpl'))
plt.show()  # Show the matplotlib figure