import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    # Create a controlled phase gate directly
    qc = QuantumCircuit(1, name=f"U^{exponent}")
    qc.cp(angle * exponent, 0, 1)  # cp is used for controlled phase gate
    phase_gate = qc.to_gate()
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"
    return phase_gate

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])  # Apply controlled phase gate to qubits j and 3
    repetition *= 2

qc.qasm(filename="qpe.qasm")