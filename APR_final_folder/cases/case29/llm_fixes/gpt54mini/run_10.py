from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import math

def qft_dagger(circ, q, n):
    """Inverse QFT on n qubits in q."""
    for j in range(n // 2):
        circ.swap(q[j], q[n - j - 1])

    for j in range(n):
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), q[j], q[m])
        circ.h(q[j])

def n_hadamard(circ, q, n):
    """Apply Hadamard to n qubits."""
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    """Prepare computational basis state from a bitstring."""
    for i, bit in enumerate(inp):
        if bit == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate |1>
build_state_vector(qpe, '1', s)

# Prepare counting register
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k): phase estimation for U = P(2πθ)
for i in range(nancilla):
    angle = 2 * math.pi * theta * (2 ** (nancilla - i - 1))
    qpe.cp(angle, q[i], s[0])

# Inverse QFT
qft_dagger(qpe, q, nancilla)

# Measurement
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = AerSimulator()
result = backend.run(qpe, shots=1000).result()
counts = result.get_counts()

print(counts)