import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    qc = QuantumCircuit(1)  # Create a quantum circuit with 1 qubit
    qc.p(angle * exponent, 0)  # Apply the phase gate to the qubit
    phase_gate = qc.to_gate().control(1)  # Create a controlled version of the phase gate
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"

    return phase_gate

qc = QuantumCircuit(4)  # Create a circuit with 4 qubits
repetition = 1
for j in range(3):
    cu = CPhase(2 * math.pi * (1 / 8), repetition)  # Get the controlled phase gate
    qc.append(cu, [j, 3])  # Correctly apply the controlled gate to qubit j and the target qubit 3
    repetition *= 2

qc.qasm(filename="qpe.qasm")