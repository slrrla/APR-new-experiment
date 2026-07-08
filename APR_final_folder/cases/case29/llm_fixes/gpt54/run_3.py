import math
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on register q in circuit circ."""
    # Reverse qubit order to match standard QFT convention
    for i in range(n // 2):
        circ.swap(q[i], q[n - i - 1])

    for i in range(n - 1, -1, -1):
        for m in range(n - i, 1, -1):
            circ.cp(-2 * math.pi / (2 ** m), q[i + m - 1], q[i])
        circ.h(q[i])

def n_hadamard(circ, q, n):
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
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

# Apply Hadamards to ancilla register
n_hadamard(qpe, q, nancilla)

# Controlled-U^{2^k} phases
for i in range(nancilla):
    angle = 2 * math.pi * theta * (2 ** (nancilla - i - 1))
    qpe.cp(angle, q[i], s[0])

# Apply inverse QFT
qft_dagger(qpe, q, nancilla)

# Measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('qasm_simulator')
tqpe = transpile(qpe, backend)
result = backend.run(tqpe, shots=1000).result()
answer = result.get_counts()

print(answer)
