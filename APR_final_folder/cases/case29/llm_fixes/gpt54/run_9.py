import math
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator


def qft_dagger(circ, qreg, n):
    """n-qubit inverse QFT on qreg in circ, including final swaps."""
    # Reverse qubit order to match standard QFT convention
    for i in range(n // 2):
        circ.swap(qreg[i], qreg[n - i - 1])

    for j in range(n - 1, -1, -1):
        for m in range(n - 1, j, -1):
            angle = -math.pi / (2 ** (m - j))
            circ.cp(angle, qreg[m], qreg[j])
        circ.h(qreg[j])


def n_hadamard(circ, qreg, n):
    """Apply Hadamard to the first n qubits in qreg."""
    for i in range(n):
        circ.h(qreg[i])


def build_state_vector(circ, inp, qreg):
    """Prepare computational basis state from binary string inp."""
    for i, bit in enumerate(inp):
        if bit == '1':
            circ.x(qreg[i])


nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate |1>
build_state_vector(qpe, '1', s)

# Put ancillas into superposition
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k), where U|1> = exp(2*pi*i*theta)|1>
# Using controlled phase on the target eigenstate qubit
for i in range(nancilla):
    power = 2 ** (nancilla - i - 1)
    angle = 2 * math.pi * theta * power
    qpe.cp(angle, q[i], s[0])

# Apply inverse QFT
qft_dagger(qpe, q, nancilla)

# Measure ancillas
qpe.measure(q, c)

backend = AerSimulator()
t_qpe = transpile(qpe, backend)
result = backend.run(t_qpe, shots=1000).result()
answer = result.get_counts()

print(answer)