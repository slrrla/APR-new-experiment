
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on register q in circ."""
    for i in range(n-1, -1, -1):
        for m in range(n - i, 1, -1):
            # use cp (controlled-phase) rather than deprecated cu1
            circ.cp(-2 * math.pi / 2**m, q[i + m - 1], q[i])
        circ.h(q[i])
        circ.barrier()

def n_hadamard(circ, q, n):
    "apply n qubits hadamard in circ on q"
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    "build state vector in circ from inp a binary string (LSB at index 0)"
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78
q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# prepare eigenstate |1> in the 's' register (single qubit)
build_state_vector(qpe, '1', s)

# Apply Hadamards to ancilla register
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k): use cp (controlled phase) with appropriate power
for i in range(nancilla):
    angle = 2 * math.pi * theta * 2**(nancilla - i - 1)
    qpe.cp(angle, q[i], s[0])

# Apply inverse QFT to ancilla
qft_dagger(qpe, q, nancilla)

# Measure ancilla into classical register
for i in range(nancilla):
    qpe.measure(q[i], c[i])

# Run on Aer qasm simulator
backend = Aer.get_backend('qasm_simulator')
shots = 2**12
job = execute(qpe, backend=backend, shots=shots)
results = job.result()
answer = results.get_counts()
print(answer)
