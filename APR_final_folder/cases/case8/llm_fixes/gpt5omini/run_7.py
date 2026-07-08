
from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# build the 3-qubit subcircuit
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# convert that circuit into a Gate (an Instruction)
gateU = circ.to_gate(label='U')     # or circ.to_instruction()

# build the larger circuit with registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# append the gate, mapping circ qubits (0,1,2) -> [qae[0], reg_b[0], reg_b[1]]
qc.append(gateU, [qae[0], reg_b[0], reg_b[1]])

# inspect as an Operator
uni = Operator(qc)
print(np.round(uni.data, 1))

# (drawing as before)
qc.draw('mpl')
