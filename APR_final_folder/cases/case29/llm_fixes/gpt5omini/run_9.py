
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
import math

def qft_dagger(circ, q):
    """n-qubit inverse QFT on register q in circ (includes final swap to fix bit order)."""
    n = len(q)
    # reverse the qubit order for correct classical bit ordering
    for i in range(n // 2):
        circ.swap(q[i], q[n - i - 1])
    # inverse QFT rotations
    for j in range(n - 1, -1, -1):
        for k in range(j + 1, n):
            # controlled phase with angle -pi/2^(k-j)
            circ.cp(-math.pi / 2 ** (k - j), q[k], q[j])
        circ.h(q[j])

def n_hadamard(circ, q, n):
    "apply n-qubit Hadamard on q"
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    "prepare computational-basis state given by binary string inp on register s"
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])

# parameters
nancilla = 3
theta = 0.78

# registers and circuit
q = QuantumRegister(nancilla, 'q')   # ancilla (phase) qubits
s = QuantumRegister(1, 's')          # system / eigenstate qubit
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# prepare eigenstate |1> on system qubit
build_state_vector(qpe, '1', s)

# Hadamards on ancilla register
n_hadamard(qpe, q, nancilla)

# controlled-U^(2^k) operations implemented as controlled-phase (cp)
for i in range(nancilla):
    exponent = 2 ** (nancilla - i - 1)
    angle = 2 * math.pi * theta * exponent
    qpe.cp(angle, q[i], s[0])

# inverse QFT on ancilla (with swap to fix order)
qft_dagger(qpe, q)

# measure ancillas
for i in range(nancilla):
    qpe.measure(q[i], c[i])

# run on simulator
backend = Aer.get_backend('qasm_simulator')
shots = 2 ** 10
job = execute(qpe, backend, shots=shots)
result = job.result()
print(result.get_counts())
