import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    # Create a single qubit phase gate
    qc = QuantumCircuit(1)
    qc.p(angle * exponent, 0)
    
    # Convert to a gate
    phase_gate = qc.to_gate()
    # Create a controlled version of the phase gate
    controlled_phase_gate = phase_gate.control(1)
    controlled_phase_gate.name = f"controlled_phase_{angle}_{exponent}"

    return controlled_phase_gate, qc

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu, Pgate = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])  # Apply the controlled gate to each qubit
    repetition *= 2

qc.qasm(filename="qpe.qasm")