from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, transpile
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    # Swap qubits
    for i in range(n // 2):
        circ.swap(q[i], q[n - i - 1])

    # Apply inverse QFT
    for j in range(n):
        for m in range(j):
            circ.cp(-math.pi / (2 ** (j - m)), q[j], q[m])
        circ.h(q[j])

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

# Prepare target eigenstate |1>
build_state_vector(qpe, '1', s)

# Hadamards on counting register
n_hadamard(qpe, q, nancilla)

# Controlled-U^{2^k} phase kicks
# Here U is a phase gate with eigenstate |1> and phase e^{i 2π theta}
for i in range(nancilla):
    qpe.cp(2 * math.pi * theta * (2 ** (nancilla - i - 1)), q[i], s[0])

# Inverse QFT on counting register
qft_dagger(qpe, q, nancilla)

# Measure counting register
for i in range(nancilla):
    qpe.measure(q[i], c[i])

backend = Aer.get_backend('qasm_simulator')
shots = 1000
tq = transpile(qpe, backend)
results = backend.run(tq, shots=shots).result()
answer = results.get_counts()

print(answer)
