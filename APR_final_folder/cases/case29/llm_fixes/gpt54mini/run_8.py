from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
import math


def qft_dagger(circ, q, n):
    """Inverse QFT on n qubits in register q."""
    for i in range(n // 2):
        circ.swap(q[i], q[n - i - 1])

    for j in range(n):
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), q[m], q[j])
        circ.h(q[j])


def n_hadamard(circ, q, n):
    """Apply Hadamard to the first n qubits."""
    for i in range(n):
        circ.h(q[i])


def build_state_vector(circ, inp, s):
    """Prepare computational basis state from bitstring inp."""
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])


nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate |1>
build_state_vector(qpe, '1', s)

# Apply Hadamards to ancilla
n_hadamard(qpe, q, nancilla)

# Controlled-U^{2^k} phases
for i in range(nancilla):
    qpe.cp(2 * math.pi * theta * 2 ** (nancilla - i - 1), q[i], s[0])

# Inverse QFT
qft_dagger(qpe, q, nancilla)

# Measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = AerSimulator()
tqpe = transpile(qpe, backend)
result = backend.run(tqpe, shots=1000).result()
counts = result.get_counts()

print(counts)