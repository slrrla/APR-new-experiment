
import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    # build single-qubit phase and make it controlled
    small = QuantumCircuit(1, name=f"U^{exponent}")
    small.p(angle * exponent, 0)
    controlled = small.to_gate().control(1)
    controlled.name = f"controlled_phase_{angle}_{exponent}"
    return controlled

qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])
    repetition *= 2

# qasm() returns a string in Terra 0.19.0 — write it into a file explicitly
qasm_text = qc.qasm()
with open("qpe.qasm", "w") as f:
    f.write(qasm_text)
