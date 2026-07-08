from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# Standard CX and CCX gates
qc.cx(0, 1)
qc.ccx(0, 1, 2)

print(qc)


from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

cx_gate = QuantumCircuit(2, name="Label").cx(0, 1)


from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

qc.append(CXGate(), [0, 1])
qc.append(CCXGate(), [0, 1, 2])

print(qc)