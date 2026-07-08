import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    # Use QASM-safe name (no '^' or float characters)
    inner_name = f"U_{exponent}"
    sub_qc = QuantumCircuit(1, name=inner_name)
    sub_qc.p(angle * exponent, 0)
    # create a controlled gate from the 1-qubit gate
    phase_gate = sub_qc.to_gate().control(1)
    # use a QASM-safe name for the controlled gate
    phase_gate.name = f"controlled_phase_{exponent}"
    return phase_gate, sub_qc

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu, _ = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])
    repetition *= 2

qc.qasm(filename="qpe.qasm")
