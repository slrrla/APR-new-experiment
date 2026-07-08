import math
from qiskit import QuantumCircuit

def cphase(angle, exponent):
    phase_circuit = QuantumCircuit(1, name=f"U^{exponent}")
    phase_circuit.p(angle * exponent, 0)
    phase_gate = phase_circuit.to_gate(label=f"phase_{angle}_{exponent}")
    controlled_phase_gate = phase_gate.control(1)
    return controlled_phase_gate

qc = QuantumCircuit(4)
repetition = 1

for j in range(3):
    cu = cphase(2 * math.pi * (1 / 8), repetition)
    qc.append(cu, [j, 3])
    repetition *= 2

# Use the newer serialization/export approach if available in your version:
print(qc)
