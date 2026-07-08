
from qiskit import QuantumRegister, QuantumCircuit
from math import pi
import numpy as np
from qiskit.quantum_info import Operator
from qiskit.circuit.library import UnitaryGate
from qiskit.visualization import plot_bloch_multivector, plot_histogram

# build the 3-qubit unitary
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)  # 8x8 matrix

# create larger circuit and append U as a gate
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# convert Operator -> UnitaryGate (or use .to_instruction())
unitary_gate = UnitaryGate(U.data, label='U')   # safe, explicit instruction
# Map circ qubit 0 -> qae[0], circ qubit 1 -> reg_b[0], circ qubit 2 -> reg_b[1]
qc.append(unitary_gate, [qae[0], reg_b[0], reg_b[1]])

# get the full 4-qubit operator for inspection
full_op = Operator(qc)
print(np.round(full_op.data, 1))
qc.draw('mpl')
