qpe.cu1(..., q[i], s[0])


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    for i in range(n - 1, -1, -1):
        for m in range(n - i, 1, -1):
            circ.cp(-2 * math.pi / (2 ** m), q[i + m - 1], q[i])
        circ.h(q[i])
        circ.barrier()

def n_hadamard(circ, q, n):
    """Apply Hadamard on n qubits in q."""
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    """Prepare a computational basis state from a binary string."""
    for i, bit in enumerate(inp):
        if bit == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate |1>
build_state_vector(qpe, '1', s)

# Hadamard on ancilla register
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k) operations
for i in range(nancilla):
    qpe.cp(2 * math.pi * theta * (2 ** (nancilla - i - 1)), q[i], s[0])

# Inverse QFT on ancillas
qft_dagger(qpe, q, nancilla)

# Measure ancillas
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = AerSimulator()
t_qpe = transpile(qpe, backend)
result = backend.run(t_qpe, shots=1000).result()
answer = result.get_counts()

print(answer)