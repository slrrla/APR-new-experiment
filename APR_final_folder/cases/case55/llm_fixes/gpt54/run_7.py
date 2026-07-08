from qiskit import QuantumCircuit

# EvolvedOp(0.5 * X) corresponds to exp(-i * 0.5 * X) = RX(1.0)
qc = QuantumCircuit(1)
qc.rx(1.0, 0)

inst = qc.to_instruction()
print(inst)


from qiskit.circuit.library import UnitaryGate
from qiskit.quantum_info import Operator
from qiskit import QuantumCircuit
import numpy as np

# Explicit matrix for exp(-i * 0.5 * X)
x = np.array([[0, 1], [1, 0]], dtype=complex)
u = np.cos(0.5) * np.eye(2) - 1j * np.sin(0.5) * x

gate = UnitaryGate(Operator(u), label="exp(-i 0.5 X)")

qc = QuantumCircuit(1)
qc.append(gate, [0])

inst = qc.to_instruction()
print(inst)