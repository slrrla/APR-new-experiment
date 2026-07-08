circuit.x(ancillaries)
circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
circuit.x(ancillaries)
circuit.x(m_qubit)


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

# Registers
search = QuantumRegister(4, "s")      # s[0], s[1], s[2], s[3]
phase = QuantumRegister(1, "m")       # phase kickback qubit
anc = QuantumRegister(3, "anc")       # anc[0]=term1, anc[1]=term2, anc[2]=work/oracle
creg = ClassicalRegister(4, "c")

qc = QuantumCircuit(search, phase, anc, creg)

# Phase ancilla in |->
qc.x(phase[0])
qc.h(phase[0])

# Uniform superposition over search space
qc.h(search)

def oracle(qc, search, phase, anc):
    """
    Mark states satisfying:
        (S0 AND S1) OR (S1 AND NOT S2 AND S3)
    using phase kickback on phase[0], then uncompute ancillas.
    """

    # term1 = S0 AND S1  -> anc[0]
    qc.ccx(search[0], search[1], anc[0])

    # term2 = S1 AND NOT S2 AND S3 -> anc[1]
    qc.x(search[2])
    qc.ccx(search[1], search[2], anc[1])   # anc[1] = S1 AND NOT S2
    qc.ccx(search[3], anc[1], anc[2])      # anc[2] = S3 AND anc[1] = S1 AND NOT S2 AND S3
    qc.ccx(search[1], search[2], anc[1])   # uncompute helper anc[1]
    qc.x(search[2])

    # Reuse anc[1] as OR result:
    # anc[1] = term1 OR term2
    # OR(a,b) = a XOR b XOR (a AND b)
    qc.cx(anc[0], anc[1])
    qc.cx(anc[2], anc[1])
    qc.ccx(anc[0], anc[2], anc[1])

    # Phase flip marked states via |->
    qc.cx(anc[1], phase[0])

    # Uncompute OR
    qc.ccx(anc[0], anc[2], anc[1])
    qc.cx(anc[2], anc[1])
    qc.cx(anc[0], anc[1])

    # Uncompute term2 and term1
    qc.ccx(search[3], anc[1], anc[2])  # note anc[1] is back to 0 here, so this would be wrong
    # Recompute helper for proper uncomputation of anc[2]
    qc.x(search[2])
    qc.ccx(search[1], search[2], anc[1])
    qc.ccx(search[3], anc[1], anc[2])
    qc.ccx(search[1], search[2], anc[1])
    qc.x(search[2])

    qc.ccx(search[0], search[1], anc[0])

def diffuser_4q(qc, search, anc, phase):
    """
    Standard 4-qubit Grover diffuser using ancillas and the phase qubit as target.
    """
    qc.h(search)
    qc.x(search)

    # Multi-controlled Z via phase ancilla prepared in |->
    qc.ccx(search[0], search[1], anc[0])
    qc.ccx(search[2], anc[0], anc[1])
    qc.ccx(search[3], anc[1], phase[0])
    qc.ccx(search[2], anc[0], anc[1])
    qc.ccx(search[0], search[1], anc[0])

    qc.x(search)
    qc.h(search)

# For N=16 and 5 marked states, ~1 Grover iteration is near-optimal.
iterations = 1

for _ in range(iterations):
    oracle(qc, search, phase, anc)
    diffuser_4q(qc, search, anc, phase)

qc.measure(search, creg)

backend = Aer.get_backend("qasm_simulator")
tqc = transpile(qc, backend)
job = backend.run(tqc, shots=1024)
result = job.result()

print(result.get_counts())


    tqc = transpile(circuit, backend)
    job = backend.run(tqc, shots=...)