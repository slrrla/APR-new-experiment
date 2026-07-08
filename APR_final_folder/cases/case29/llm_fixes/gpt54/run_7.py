from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
import math


def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on register q in circuit circ."""
    # Reverse qubit order to match standard QFT convention
    for i in range(n // 2):
        circ.swap(q[i], q[n - i - 1])

    for j in range(n):
        # Apply controlled phase rotations
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), q[m], q[j])
        circ.h(q[j])


def n_hadamard(circ, q, n):
    """Apply Hadamard to first n qubits in q."""
    for i in range(n):
        circ.h(q[i])


def build_state_vector(circ, inp, s):
    """Prepare computational basis state from binary string inp on register s."""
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

# Apply Hadamards to counting register
n_hadamard(qpe, q, nancilla)

# Apply controlled-U^(2^k), where U|1> = exp(2πiθ)|1>
for i in range(nancilla):
    power = 2 ** (nancilla - i - 1)
    angle = 2 * math.pi * theta * power
    qpe.cp(angle, q[i], s[0])

# Apply inverse QFT
qft_dagger(qpe, q, nancilla)

# Measure counting register
qpe.measure(q, c)

backend = AerSimulator()
tqc = transpile(qpe, backend)
result = backend.run(tqc, shots=1000).result()
answer = result.get_counts()

print(answer)