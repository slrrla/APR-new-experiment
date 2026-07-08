
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
import math

def qft_dagger(circ, q, n):
    """n-qubit inverse QFT on q in circ."""
    for i in range(n-1, -1, -1):
        for m in range(n - i, 1, -1):
            # use controlled-phase (cp) instead of deprecated cu1
            circ.cp(-2 * math.pi / 2**m, q[i + m - 1], q[i])
        circ.h(q[i])
        circ.barrier()

def n_hadamard(circ, q, n):
    "apply n-qubit Hadamards in circ on q"
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, s):
    "build state vector in circ from inp a binary string"
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(s[i])

# parameters
nancilla = 3
theta = 0.78

# registers and circuit
q = QuantumRegister(nancilla, 'q')   # ancilla / counting register
s = QuantumRegister(1, 's')          # state register (single qubit)
c = ClassicalRegister(nancilla, 'c') # classical bits for ancilla measurement
qpe = QuantumCircuit(q, s, c)

# prepare |1> on the state register
build_state_vector(qpe, '1', s)

# apply Hadamards on ancilla (counting) register
n_hadamard(qpe, q, nancilla)

# controlled-U^(2^k) operations: use cp (controlled phase)
for i in range(nancilla):
    exponent = 2**(nancilla - i - 1)
    qpe.cp(2 * math.pi * theta * exponent, q[i], s[0])

# inverse QFT on ancilla
qft_dagger(qpe, q, nancilla)

# measure ancilla
for i in range(nancilla):
    qpe.measure(q[i], c[i])

# execute on Aer simulator
backend = Aer.get_backend('aer_simulator')   # modern Aer backend name
shots = 2**10  # or keep whatever shot count you need
results = execute(qpe, backend, shots=shots).result()
answer = results.get_counts()
print(answer)
