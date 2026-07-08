import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    qc = QuantumCircuit(1)  # Define a qc with 1 qubit
    qc.p(angle * exponent, 0)  # Apply the phase gate on qubit 0
    phase_gate = qc.to_gate()
    phase_gate = phase_gate.control(1)  # Create the controlled phase gate
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"

    return phase_gate, qc

qc = QuantumCircuit(4)  # 4 qubit quantum circuit
repetition = 1
for j in range(3):
    cu, _ = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])  # Append the controlled gate to qubits j and 3
    repetition *= 2

qc.qasm(filename="qpe.qasm")

# Qiskit Terra version: 0.19.0
# URL: https://github.com/Qiskit/qiskit/issues/8402
# Type: No longer raises TypeError