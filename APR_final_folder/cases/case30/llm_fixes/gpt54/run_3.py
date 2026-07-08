from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

# Registers
m_qubit = QuantumRegister(1, "m")
search_register = QuantumRegister(4, "s")
result_register = ClassicalRegister(4, "c")
anc = QuantumRegister(3, "anc")
circuit = QuantumCircuit(search_register, result_register, m_qubit, anc)

# Phase kickback qubit |->
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Uniform superposition on search space
circuit.h(search_register)

def oracle(qc, s, m, a):
    # a[1] = s1 & ~s2 & s3
    qc.x(s[2])
    qc.ccx(s[1], s[2], a[0])
    qc.ccx(s[3], a[0], a[1])
    qc.x(s[2])

    # a[2] = s0 & s1
    qc.ccx(s[0], s[1], a[2])

    # Mark if (a[1] OR a[2]) using phase kickback qubit m in |->
    qc.x(a[1])
    qc.x(a[2])
    qc.ccx(a[1], a[2], m[0])
    qc.x(a[1])
    qc.x(a[2])
    qc.cx(a[1], m[0])
    qc.cx(a[2], m[0])

    # Uncompute ancillas
    qc.ccx(s[0], s[1], a[2])

    qc.x(s[2])
    qc.ccx(s[3], a[0], a[1])
    qc.ccx(s[1], s[2], a[0])
    qc.x(s[2])

def diffuser(qc, s, a):
    qc.h(s)
    qc.x(s)

    # Multi-controlled phase flip on |1111>
    qc.h(s[3])
    qc.ccx(s[0], s[1], a[0])
    qc.ccx(s[2], a[0], a[1])
    qc.ccx(a[1], s[3], a[2])
    qc.ccx(s[2], a[0], a[1])
    qc.ccx(s[0], s[1], a[0])
    qc.h(s[3])

    qc.x(s)
    qc.h(s)

# Two Grover iterations
for _ in range(2):
    oracle(circuit, search_register, m_qubit, anc)
    diffuser(circuit, search_register, anc)

circuit.measure(search_register, result_register)

backend = Aer.get_backend("qasm_simulator")
compiled = transpile(circuit, backend)
job = backend.run(compiled, shots=1024)
result = job.result()

print(result.get_counts())
