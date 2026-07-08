from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    for j in range(n // 2):
        circ.swap(q[j], q[n - j - 1])

    for j in range(n):
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), q[m], q[j])
        circ.h(q[j])

def n_hadamard(circ, q, n):
    """Apply Hadamard to first n qubits."""
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    """Prepare computational basis state from a binary string."""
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

# Put counting register into superposition
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k), here U = phase rotation with eigenphase theta
for i in range(nancilla):
    qpe.cp(2 * math.pi * theta * 2**(nancilla - i - 1), q[i], s[0])

# Apply inverse QFT
qft_dagger(qpe, q, nancilla)

# Measure counting register
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('aer_simulator')
shots = 1000

compiled = transpile(qpe, backend)
results = backend.run(compiled, shots=shots).result()
answer = results.get_counts()

print(answer)
