
from qiskit import *
import qiskit.quantum_info as qi
from qiskit.circuit.library import CXGate  # preferred import path

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0,1)

qc.draw('mpl')

# this remains valid
qi.Operator.from_label('HI')

# fixed: build the Operator from the CX gate object (or use qi.Operator(qc) for the whole circuit)
qi.Operator(CXGate())
