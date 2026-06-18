from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ (using cp for controlled-phase)."""
    for i in range(n-1, -1, -1):
        # apply controlled rotations from qubits j = i+1..n-1 onto q[i]
        for m in range(n - i, 1, -1):
            # angle = -2*pi / 2^m  (inverse QFT)
            circ.cp(-2 * math.pi / (2 ** m), q[i + m - 1], q[i])
        circ.h(q[i])

def n_hadamard(circ, q, n):
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    # inp is a binary string with length equal to len(s)
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')   # ancilla / counting qubits
s = QuantumRegister(1, 's')          # system qubit (state with phase)
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# prepare system state |1>
build_state_vector(qpe, '1', s)

# Hadamards on ancilla / counting qubits
n_hadamard(qpe, q, nancilla)

# apply controlled-U^(2^k) where U imparts phase 2*pi*theta on |1>
for i in range(nancilla):
    exponent = 2 ** (nancilla - i - 1)
    angle = 2 * math.pi * theta * exponent
    # use cp (controlled phase) in modern Qiskit
    qpe.cp(angle, q[i], s[0])

# inverse QFT on ancilla
qft_dagger(qpe, q, nancilla)

# measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('qasm_simulator')
shots = 1000
job = execute(qpe, backend=backend, shots=shots)
results = job.result()
print(results.get_counts())
