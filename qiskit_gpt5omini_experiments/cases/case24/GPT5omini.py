from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, IBMQ

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

# In a Jupyter notebook you can enable inline plotting with:
# %matplotlib inline

# draw (optional)
circuit.draw(output='mpl')

# apply H to the first qubit — use indexing, not calling
circuit.h(qr[0])
# alternatively: circuit.h(0)
