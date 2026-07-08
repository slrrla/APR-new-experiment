from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import matplotlib.pyplot as plt

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
Qc = QuantumCircuit(qr, cr)

fig = Qc.draw(output='mpl')  # returns a matplotlib.figure.Figure
fig.suptitle('This is the initial state')
plt.show()                    # show the figure in script environments
