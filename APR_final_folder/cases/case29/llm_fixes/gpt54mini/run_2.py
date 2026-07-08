from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    for j in range(n // 2):
        circ.swap(q[j], q[n - j - 1])

    for j in range(n):
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), q[j], q[m])
        circ.h(q[j])

def n_hadamard(circ, q, n):
    """Apply Hadamard on n qubits."""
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

# Prepare eigenstate / target state
build_state_vector(qpe, '1', s)

# Put counting register into superposition
n_hadamard(qpe, q, nancilla)

# Controlled-U operations
for i in range(nancilla):
    qpe.cp(2 * math.pi * theta * (2 ** (nancilla - i - 1)), q[i], s[0])

# Inverse QFT on counting register
qft_dagger(qpe, q, nancilla)

# Measure counting register
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = AerSimulator()
shots = 1000
result = backend.run(qpe, shots=shots).result()
answer = result.get_counts()

print(answer)
