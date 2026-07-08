
import math
from qiskit import QuantumCircuit

def CPhase(angle, exponent):
    sub = QuantumCircuit(1, name=f"U_{exponent}")
    sub.p(angle * exponent, 0)
    base = sub.to_gate(label=f"U_{exponent}")
    ctrl = base.control(1)
    ctrl.name = f"controlled_phase_{angle}_{exponent}"
    return ctrl

main_qc = QuantumCircuit(4)
repetition = 1
for j in range(3):
    cu = CPhase(2 * math.pi * (1 / 8), repetition)
    # pass Qubit objects from main_qc (control first, then target)
    main_qc.append(cu, [main_qc.qubits[j], main_qc.qubits[3]])
    repetition *= 2

main_qc.qasm(filename="qpe.qasm")
