from qiskit import *
from qiskit.extensions import HGate, CXGate
import qiskit.quantum_info as qi
import numpy as np

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# no issues with the below line
qi.Operator.from_label('H')

# Correctly create a CNOT operator
cnot_matrix = np.array([[1, 0, 0, 0], 
                         [0, 1, 0, 0], 
                         [0, 0, 0, 1], 
                         [0, 0, 1, 0]])

cnot_operator = qi.Operator(cnot_matrix)