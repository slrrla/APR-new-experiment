from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, "q")
cr = ClassicalRegister(2, "c")

qc = QuantumCircuit(qr, cr)

print("This is the initial state")
print(qc.draw(output="text"))
print("")


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import matplotlib.pyplot as plt

qr = QuantumRegister(2, "q")
cr = ClassicalRegister(2, "c")

qc = QuantumCircuit(qr, cr)

print("This is the initial state")
fig = qc.draw(output="mpl")
plt.show()