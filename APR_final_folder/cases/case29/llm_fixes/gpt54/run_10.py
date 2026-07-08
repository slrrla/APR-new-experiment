from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
import math


def qft_dagger(circ, qreg, n):
    """n-qubit inverse QFT on qreg in circ."""
    # Reverse qubit order
    for i in range(n // 2):
        circ.swap(qreg[i], qreg[n - i - 1])

    # Apply inverse QFT
    for j in range(n):
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), qreg[m], qreg[j])
        circ.h(qreg[j])


def n_hadamard(circ, qreg, n):
    """Apply Hadamard to first n qubits in qreg."""
    for i in range(n):
        circ.h(qreg[i])


def build_state_vector(circ, inp, qreg):
    """Prepare computational basis state from binary string inp."""
    for i, bit in enumerate(inp):
        if bit == '1':
            circ.x(qreg[i])


# Parameters
nancilla = 3
theta = 0.78
shots = 1000

# Registers
q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

# Circuit
qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate |1> for phase gate P(2πθ)
build_state_vector(qpe, '1', s)

# Put ancillas in superposition
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^i), where U = phase(2πθ) acting on |1>
for i in range(nancilla):
    angle = 2 * math.pi * theta * (2 ** i)
    qpe.cp(angle, q[i], s[0])

# Apply inverse QFT
qft_dagger(qpe, q, nancilla)

# Measure ancillas
qpe.measure(q, c)

# Simulate
backend = AerSimulator()
t_qpe = transpile(qpe, backend)
result = backend.run(t_qpe, shots=shots).result()

answer = result.get_counts()
print(answer)