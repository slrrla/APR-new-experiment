from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

qc.append(CXGate(label='Label', ctrl_state=0), [0, 1])
qc.append(CCXGate(label='Label', ctrl_state=1), [0, 1, 2])
