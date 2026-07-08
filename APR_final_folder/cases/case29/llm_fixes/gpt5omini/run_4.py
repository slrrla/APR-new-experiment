
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ (uses controlled-phase cp)."""
    for i in range(n-1, -1, -1):
        # apply controlled phase rotations with decreasing m
        for m in range(n - i, 1, -1):
            angle = -2 * math.pi / (2 ** m)
            circ.cp(angle, q[i + m - 1], q[i])
        circ.h(q[i])
        circ.barrier()

def n_hadamard(circ, q, n):
    "apply n-qubit Hadamards on register q"
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    "build state vector in circ from inp a binary string (LSB at index 0)"
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')   # ancilla/phase register
s = QuantumRegister(1, 's')          # single-system qubit
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# prepare |1> on the system qubit
build_state_vector(qpe, '1', s)

# Applying Hadamard on ancilla qubits
n_hadamard(qpe, q, nancilla)

# Controlled-U^2^k: use cp (controlled phase) with proper angle
for i in range(nancilla):
    exponent = nancilla - i - 1
    angle = 2 * math.pi * theta * (2 ** exponent)
    qpe.cp(angle, q[i], s[0])

# Applying inverse QFT on ancilla
qft_dagger(qpe, q, nancilla)

# Measure ancilla qubits
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('qasm_simulator')
shots = 2 ** 10   # pick desired number of shots
results = execute(qpe, backend, shots=shots).result()
answer = results.get_counts()
print(answer)
