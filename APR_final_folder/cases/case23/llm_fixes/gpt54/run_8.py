from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, "q")
cr = ClassicalRegister(2, "c")

qc = QuantumCircuit(qr, cr)

print("This is the initial state")
print(qc.draw(output="text"))
print("")


- In Jupyter environments, graphical rendering is typically done by returning the figure object directly or calling: