
from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator
# modern import for UnitaryGate:
from qiskit.circuit.library import UnitaryGate
from qiskit.visualization import plot_bloch_multivector, plot_histogram

# build 3-qubit unitary
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)            # U.data is 8x8

# target circuit with 4 qubits (two registers of size 2)
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# convert the Operator (matrix) into a UnitaryGate and append it
unitary_gate = UnitaryGate(U.data, label='U')
qc.append(unitary_gate, [qae[0], reg_b[0], reg_b[1]])

# now you can get an Operator for the whole circuit
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')
