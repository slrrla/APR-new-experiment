from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# Standard CNOT (control qubit 0 -> target qubit 1)
qc.cx(0, 1)

# Standard Toffoli (controls qubits 0,1 -> target qubit 2)
qc.ccx(0, 1, 2)

print(qc)


from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Controlled-X with control state '0' on qubit 0, target qubit 1
cx_ctrl0 = XGate().control(1, ctrl_state=0)
qc.append(cx_ctrl0, [0, 1])

# Standard Toffoli
qc.ccx(0, 1, 2)

print(qc)