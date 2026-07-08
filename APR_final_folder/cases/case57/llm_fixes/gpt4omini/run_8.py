import math
from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister

def CPhase(angle, exponent):
    qc = QuantumCircuit(1, name=f"U^{exponent}")
    qc.p(angle, 0)  # Set the phase angle for the single qubit
    phase_gate = qc.to_gate().control(1)  # Create a controlled version of the single qubit phase gate
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"

    return phase_gate, qc

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu, Pgate = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])  # Apply the controlled gate to the specified qubits
    repetition *= 2
qc.qasm(filename="qpe.qasm")