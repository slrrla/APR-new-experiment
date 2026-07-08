from qiskit import QuantumCircuit
from qiskit.extensions import HGate, CXGate
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# no issues with the below line
qi.Operator.from_label('H')

# corrected way to create the CX gate operator
cx_matrix = CXGate().to_matrix()
cx_operator = qi.Operator(cx_matrix)