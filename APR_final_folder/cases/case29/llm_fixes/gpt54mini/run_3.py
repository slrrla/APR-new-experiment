from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, BasicAer
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    for i in range(n - 1, -1, -1):
        for m in range(n - i - 1, 0, -1):
            circ.cp(-2 * math.pi / (2 ** (m + 1)), q[i + m], q[i])
        circ.h(q[i])
        circ.barrier()

def n_hadamard(circ, q, n):
    """Apply Hadamard to n qubits in circ on q."""
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    """Build basis state from binary string inp."""
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])

nancilla = 3
theta = 0.78

q = QuantumRegister(nancilla, 'q')
s = QuantumRegister(1, 's')
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate |1>
build_state_vector(qpe, '1', s)

# Hadamards on ancilla
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k): phase kickback on eigenstate qubit
for i in range(nancilla):
    qpe.cp(2 * math.pi * theta * (2 ** (nancilla - i - 1)), q[i], s[0])

# Inverse QFT on ancilla
qft_dagger(qpe, q, nancilla)

# Measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = BasicAer.get_backend('qasm_simulator')
shots = 2**17
results = execute(qpe, backend, shots=shots).result()
answer = results.get_counts()

print(answer)
