
import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    # build a 1-qubit phase circuit and convert it to a controlled gate
    one_q = QuantumCircuit(1, name=f"U_e{exponent}")       # avoid '^'
    one_q.p(angle * exponent, 0)
    gate = one_q.to_gate()
    cgate = gate.control(1)
    # set a QASM-safe name: only letters, digits and underscores
    cgate.name = f"controlled_phase_e{exponent}"
    return cgate, one_q

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu, _ = CPhase(2 * math.pi * (1/8), repetition)
    qc.append(cu, [j, 3])
    repetition *= 2

qc.qasm(filename="qpe.qasm")
