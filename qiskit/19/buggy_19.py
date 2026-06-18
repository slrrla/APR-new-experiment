from qiskit import *
#from qiskit.extensions import HGate, CXGate
from qiskit.circuit.library import HGate, CXGate #Saumya: Add for compatibility for 1.0.0 and 1.1.1
import qiskit.quantum_info as qi
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0,1)

qc.draw('mpl')

# no issues with the below line
qi.Operator.from_label('HI')

# error at this line
qi.Operator.from_label('CX')
