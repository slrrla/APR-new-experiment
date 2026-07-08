
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, IBMQ

qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')
circuit = QuantumCircuit(qr, cr)

# If running in a Jupyter notebook you can enable plotting with:
# %matplotlib inline

circuit.h(qr[0])
circuit.draw(output='mpl')
