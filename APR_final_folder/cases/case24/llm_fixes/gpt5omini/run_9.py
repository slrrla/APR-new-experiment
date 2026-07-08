
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# apply Hadamard on the first qubit of the quantum register
circuit.h(qr[0])

# draw (in a Jupyter notebook, output='mpl' returns a Matplotlib figure)
circuit.draw(output='mpl')
