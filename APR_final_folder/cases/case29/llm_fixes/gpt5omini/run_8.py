
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    for i in range(n-1, -1, -1):
        for m in range(n - i, 1, -1):
            # use controlled-phase (cp) which applies U1 on target when control=1
            circ.cp(-2 * math.pi / 2**m, q[i + m - 1], q[i])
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
q = QuantumRegister(nancilla, 'q')   # ancilla register (phase register)
s = QuantumRegister(1, 's')         # system/eigenstate register (single qubit)
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# prepare eigenstate |1> on the system register
build_state_vector(qpe, '1', s)

# Applying hadamard on ancilla (phase register)
n_hadamard(qpe, q, nancilla)

# apply controlled-U^(2^k) operations; implement U as U1(2*pi*theta) on the system qubit
for i in range(nancilla):
    # power = 2^(nancilla-i-1)
    lam = 2 * math.pi * theta * 2**(nancilla - i - 1)
    qpe.cp(lam, q[i], s[0])   # controlled phase (controlled-U)

# Applying inverse QFT on ancilla
qft_dagger(qpe, q, nancilla)

# measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('qasm_simulator')
shots = 2**10   # example: 1024 shots; choose as needed
results = execute(qpe, backend, shots=shots).result()
answer = results.get_counts()
print(answer)
