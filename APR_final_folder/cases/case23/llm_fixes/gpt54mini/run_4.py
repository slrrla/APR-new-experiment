from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from matplotlib import pyplot as plt

qr = QuantumRegister(2)
cr = ClassicalRegister(2)

Qc = QuantumCircuit(qr, cr)

print("This is the initial state")
fig = Qc.draw(output='mpl')
plt.show()
print("")
