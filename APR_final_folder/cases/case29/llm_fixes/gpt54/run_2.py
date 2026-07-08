import math
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    # Reverse qubit order
    for i in range(n // 2):
        circ.swap(q[i], q[n - i - 1])

    for i in range(n):
        for m in range(i):
            circ.cp(-math.pi / (2 ** (i - m)), q[m], q[i])
        circ.h(q[i])
        circ.barrier()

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
n_hadamard(qpe, q, nancilla)

for i in range(nancilla):
    qpe.cp(2 * math.pi * theta * (2 ** (nancilla - i - 1)), q[i], s[0])

qft_dagger(qpe, q, nancilla)

for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('aer_simulator')
tqc = transpile(qpe, backend)
result = backend.run(tqc, shots=1000).result()
answer = result.get_counts()

print(answer)
