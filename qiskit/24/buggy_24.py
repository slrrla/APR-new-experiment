import qiskit
from qiskit import *
#from qiskit import IBMQ  #Saumya: Removed for compatibility for 1.0.0 and 1.1.1
qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)
#%matplotlib inline
circuit.draw(output='mpl')
circuit.h(qr(0))
