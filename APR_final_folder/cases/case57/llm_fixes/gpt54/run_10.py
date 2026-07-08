qasm_str = qc.qasm()
with open("qpe.qasm", "w") as f:
    f.write(qasm_str)


import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    # Single-qubit phase gate U = P(angle * exponent)
    base = QuantumCircuit(1, name=f"U^{exponent}")
    base.p(angle * exponent, 0)

    # Create controlled version
    phase_gate = base.to_gate().control(1)
    phase_gate.name = f"controlled_phase_{angle}_{exponent}"

    return phase_gate

qc = QuantumCircuit(4)
repetition = 1

for j in range(3):
    cu = CPhase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])   # control=j, target=3
    repetition *= 2

# Export QASM correctly for Terra 0.19.0
qasm_str = qc.qasm()
with open("qpe.qasm", "w") as f:
    f.write(qasm_str)