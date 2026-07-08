from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

qc.append(CXGate(ctrl_state=0, label='Label'), [0, 1])
qc.append(CCXGate(ctrl_state=1, label='Label'), [0, 1, 2])
