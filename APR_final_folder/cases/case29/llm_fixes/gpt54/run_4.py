import math
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    for i in range(n - 1, -1, -1):
        for m in range(n - i, 1, -1):
            circ.cp(-2 * math.pi / (2 ** m), q[i + m - 1], q[i])
        circ.h(q[i])
        circ.barrier()

def n_hadamard(circ, q, n):
    """Apply Hadamard to first n qubits in q."""
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    """Prepare computational basis state from binary string inp on register s."""
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

build_state_vector(qpe, '1', s)

# Apply Hadamards on ancilla
n_hadamard(qpe, q, nancilla)

# Controlled phase applications for QPE
for i in range(nancilla):
    angle = 2 * math.pi * theta * (2 ** (nancilla - i - 1))
    qpe.cp(angle, q[i], s[0])

# Apply inverse QFT
qft_dagger(qpe, q, nancilla)

# Measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = AerSimulator()
tqc = transpile(qpe, backend)
result = backend.run(tqc, shots=1000).result()
answer = result.get_counts()

print(answer)
