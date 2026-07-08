from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

# Registers
search = QuantumRegister(4, "s")
phase = QuantumRegister(1, "m")
anc = QuantumRegister(3, "a")
creg = ClassicalRegister(4, "c")

qc = QuantumCircuit(search, phase, anc, creg)

# Phase kickback qubit in |-> = (|0> - |1>)/sqrt(2)
qc.x(phase[0])
qc.h(phase[0])

# Uniform superposition over search space
qc.h(search)

def oracle(qc, search, phase, anc):
    # anc[1] = S1 * !S2 * S3
    qc.x(search[2])
    qc.ccx(search[1], search[2], anc[0])
    qc.ccx(search[3], anc[0], anc[1])
    qc.x(search[2])

    # anc[2] = S0 * S1
    qc.ccx(search[0], search[1], anc[2])

    # Compute OR of anc[1], anc[2] into anc[0]
    # OR(a,b) = NOT((NOT a) AND (NOT b))
    qc.x(anc[1])
    qc.x(anc[2])
    qc.ccx(anc[1], anc[2], anc[0])
    qc.x(anc[0])
    qc.x(anc[1])
    qc.x(anc[2])

    # Phase flip when oracle condition is true
    qc.cx(anc[0], phase[0])

    # Uncompute OR
    qc.x(anc[1])
    qc.x(anc[2])
    qc.x(anc[0])
    qc.ccx(anc[1], anc[2], anc[0])
    qc.x(anc[1])
    qc.x(anc[2])

    # Uncompute anc[2] = S0 * S1
    qc.ccx(search[0], search[1], anc[2])

    # Uncompute anc[1] = S1 * !S2 * S3
    qc.x(search[2])
    qc.ccx(search[3], anc[0], anc[1])
    qc.ccx(search[1], search[2], anc[0])
    qc.x(search[2])

def diffuser(qc, search, phase, anc):
    qc.h(search)
    qc.x(search)

    # Multi-controlled phase flip on |1111>
    qc.ccx(search[0], search[1], anc[0])
    qc.ccx(search[2], anc[0], anc[1])
    qc.ccx(search[3], anc[1], phase[0])
    qc.ccx(search[2], anc[0], anc[1])
    qc.ccx(search[0], search[1], anc[0])

    qc.x(search)
    qc.h(search)

# Two Grover iterations
for _ in range(2):
    oracle(qc, search, phase, anc)
    diffuser(qc, search, phase, anc)

qc.measure(search, creg)

backend = Aer.get_backend("qasm_simulator")
tqc = transpile(qc, backend)
job = backend.run(tqc, shots=1024)
result = job.result()

print(result.get_counts())
