from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
import matplotlib.pyplot as plt

qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')

Qc = QuantumCircuit(qr, cr)

print('This is the initial state')
fig = Qc.draw(output='mpl')
plt.show()
