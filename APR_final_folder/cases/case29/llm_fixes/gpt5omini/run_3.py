
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    for i in range(n-1, -1, -1):
        # apply controlled phase rotations from higher qubits to q[i]
        for m in range(n - i, 1, -1):
            circ.cp(-2 * math.pi / 2**m, q[i + m - 1], q[i])   # use cp (controlled-phase)
        circ.h(q[i])
        circ.barrier()

def n_hadamard(circ, q, n):
    "apply n qubits hadamard in circ on q"
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    "build state vector in circ from inp a binary string"
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78
q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# prepare system in |1>
build_state_vector(qpe, '1', s)

# Applying hadamard on ancilla
n_hadamard(qpe, q, nancilla)

# controlled-U^(2^k) operations: use cp for controlled phase
for i in range(nancilla):
    power = 2**(nancilla - i - 1)
    angle = 2 * math.pi * theta * power
    qpe.cp(angle, q[i], s[0])

# Applying inverse QFT on ancillas
qft_dagger(qpe, q, nancilla)

# measure ancillas
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('qasm_simulator')
shots = 1024
results = execute(qpe, backend, shots=shots).result()
answer = results.get_counts()
print(answer)
