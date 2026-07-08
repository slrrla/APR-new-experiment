import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    qc = QuantumCircuit(1, name=f"U^{exponent}")
    qc.p(angle * exponent, 0)
    phase_gate = qc.to_gate().control(1)
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"
    return phase_gate, qc

qc = QuantumCircuit(4)
repetition = 1

for j in range(3):
    cu, Pgate = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])
    repetition *= 2

# Terra 0.19: qasm() returns a string; write it manually to a file.
qasm_str = qc.qasm()
with open("qpe.qasm", "w") as f:
    f.write(qasm_str)