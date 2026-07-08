import math
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

def qft_dagger(circ, qreg, n):
    """n-qubit inverse QFT on qreg in circ, including swaps."""
    for i in range(n // 2):
        circ.swap(qreg[i], qreg[n - i - 1])

    for j in range(n):
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), qreg[m], qreg[j])
        circ.h(qreg[j])

def n_hadamard(circ, qreg, n):
    for i in range(n):
        circ.h(qreg[i])

def build_state_vector(circ, inp, qreg):
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(qreg[i])

nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

build_state_vector(qpe, '1', s)
n_hadamard(qpe, q, nancilla)

for i in range(nancilla):
    angle = 2 * math.pi * theta * (2 ** (nancilla - i - 1))
    qpe.cp(angle, q[i], s[0])

qft_dagger(qpe, q, nancilla)
qpe.measure(q, c)

backend = AerSimulator()
tqc = transpile(qpe, backend)
result = backend.run(tqc, shots=1000).result()
answer = result.get_counts()

print(answer)
