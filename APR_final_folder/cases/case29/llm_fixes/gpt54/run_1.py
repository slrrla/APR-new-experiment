import math
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile

# Prefer Aer if available
try:
    from qiskit_aer import AerSimulator
    backend = AerSimulator()
except ImportError:
    from qiskit.providers.basic_provider import BasicSimulator
    backend = BasicSimulator()


def qft_dagger(circ, qreg, n):
    """n-qubit inverse QFT on qreg in circ."""
    # Reverse qubit order to match standard QFT convention
    for i in range(n // 2):
        circ.swap(qreg[i], qreg[n - i - 1])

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


nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate |1>
build_state_vector(qpe, '1', s)

# Hadamards on ancilla
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k), where U|1> = exp(2πiθ)|1>
for i in range(nancilla):
    angle = 2 * math.pi * theta * (2 ** (nancilla - i - 1))
    qpe.cp(angle, q[i], s[0])

# Inverse QFT
qft_dagger(qpe, q, nancilla)

# Measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

shots = 1000
tqc = transpile(qpe, backend)
result = backend.run(tqc, shots=shots).result()
answer = result.get_counts()

print(answer)
