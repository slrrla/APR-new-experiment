from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator
import math

def qft_dagger(circ, q, n):
    """Inverse QFT on n qubits in register q."""
    for j in range(n // 2):
        circ.swap(q[j], q[n - j - 1])

    for j in range(n):
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), q[m], q[j])
        circ.h(q[j])

def n_hadamard(circ, q, n):
    """Apply Hadamard on n qubits."""
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    """Prepare computational basis state from a binary string."""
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

# Put ancilla into superposition
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k): phase kickback on the eigenstate qubit
for i in range(nancilla):
    power = 2 ** (nancilla - i - 1)
    qpe.cp(2 * math.pi * theta * power, q[i], s[0])

# Inverse QFT on ancilla
qft_dagger(qpe, q, nancilla)

# Measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = AerSimulator()
result = backend.run(qpe, shots=1000).result()
counts = result.get_counts()

print(counts)