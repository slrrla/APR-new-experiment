import math
from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseGate

def CPhase(angle, exponent):
    # Build the single-qubit phase gate directly
    phase_gate = PhaseGate(angle * exponent).control(1)
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"
    return phase_gate

qc = QuantumCircuit(4)

repetition = 1
for j in range(3):
    cu = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])   # control qubit j, target qubit 3
    repetition *= 2

qc.qasm(filename="qpe.qasm")