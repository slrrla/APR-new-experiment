from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import Aer
import math

def qft_dagger(circ, q, n):
    """Inverse QFT on n qubits."""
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
    """Prepare computational basis state from bitstring inp."""
    for i, bit in enumerate(inp):
        if bit == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate
build_state_vector(qpe, '1', s)

# Hadamards on ancilla
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k)
for i in range(nancilla):
    power = 2 ** (nancilla - i - 1)
    qpe.cp(2 * math.pi * theta * power, q[i], s[0])

# Inverse QFT
qft_dagger(qpe, q, nancilla)

# Measurement
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('qasm_simulator')
result = backend.run(qpe, shots=1000).result()
answer = result.get_counts()

print(answer)
