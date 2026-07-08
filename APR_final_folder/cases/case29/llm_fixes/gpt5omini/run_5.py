
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
import math

def qft_dagger(circ, q):
    """n-qubit inverse QFT on register q in circuit circ.
       Uses the conventional controlled-phase angles: -pi / 2**(j-m)
       (keeps the swap stage — remove swaps if you want the bit order unchanged)."""
    n = len(q)
    # optional swaps to reverse qubit order (QFT usually includes swaps);
    # QPE examples often omit them — include if you want the MSB<->LSB reorder:
    for i in range(n // 2):
        circ.swap(q[i], q[n - i - 1])
    # apply controlled rotations and H gates
    for j in range(n):
        # j is the control (more-significant) index in textbook notation for this loop
        for m in range(j):
            # controlled phase with angle -pi / 2**(j-m)
            # cp is the controlled-phase (preferred to cu1 in modern Qiskit)
            try:
                circ.cp(-math.pi / 2**(j - m), q[j], q[m])
            except AttributeError:
                # fallback for older Qiskit versions
                circ.cu1(-math.pi / 2**(j - m), q[j], q[m])
        circ.h(q[j])

def n_hadamard(circ, q, n):
    "apply n qubits hadamard in circ on q"
    for i in range(n):
        circ.h(q[i])

def build_state_vector(circ, inp, reg):
    "build computational-basis state in reg according to binary string inp (LSB at index 0 of string)"
    # If inp is given MSB->LSB, you may need to reverse indexing depending on register ordering.
    for i, e in enumerate(inp):
        if e == '1':
            circ.x(reg[i])

# parameters
nancilla = 3
theta = 0.78

# registers and circuit
q = QuantumRegister(nancilla, 'q')  # ancilla (phase) register
s = QuantumRegister(1, 's')         # system register (single qubit)
c = ClassicalRegister(nancilla, 'c')

qpe = QuantumCircuit(q, s, c)

# prepare system eigenstate |1>
build_state_vector(qpe, '1', s)

# apply Hadamards to ancilla (phase) qubits
n_hadamard(qpe, q, nancilla)

# controlled-U^(2^k) applications: here U = U1(2*pi*theta) on the system qubit
# so U^(2^k) = U1(2*pi*theta*2^k)
for i in range(nancilla):
    exponent = 2**(nancilla - i - 1)  # corresponds to 2^k depending on ancilla order
    lam = 2 * math.pi * theta * exponent
    # control is q[i], target is s[0]
    try:
        qpe.cp(lam, q[i], s[0])   # use cp if available (controlled-phase)
    except AttributeError:
        qpe.cu1(lam, q[i], s[0])  # fallback for older versions

# inverse QFT on ancilla
qft_dagger(qpe, q)

# measure ancilla qubits
for i in range(nancilla):
    qpe.measure(q[i], c[i])

# execute
backend = Aer.get_backend('qasm_simulator')
shots = 1024
job = execute(qpe, backend, shots=shots)
results = job.result()
counts = results.get_counts()
print(counts)
