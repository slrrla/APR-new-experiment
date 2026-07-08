import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    qc = QuantumCircuit(1, name=f"U^{exponent}")
    qc.p(angle * exponent, 0)  # Create the phase gate
    phase_gate = qc.to_gate().control(1)  # Convert to controlled gate
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"
    return phase_gate

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu = CPhase(2 * math.pi * (1 / 8), repetition)  # Get the controlled phase gate
    qc.append(cu, [j, 3])  # Apply the controlled gate to qubits j (control) and 3 (target)
    repetition *= 2

qc.qasm(filename="qpe.qasm")