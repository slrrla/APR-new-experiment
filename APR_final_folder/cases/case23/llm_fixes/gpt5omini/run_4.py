
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import matplotlib.pyplot as plt

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
Qc = QuantumCircuit(qr, cr)

print('This is the initial state')
fig = Qc.draw(output='mpl')   # returns matplotlib.figure.Figure
plt.show()                    # actually render the figure (or use plt.savefig(...))
