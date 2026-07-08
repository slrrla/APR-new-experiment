import math
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator


def qft_dagger(circ, qreg, n):
    """n-qubit inverse QFT on qreg in circ."""
    # Reverse qubit order to match standard QFT/IQFT convention
    for i in range(n // 2):
        circ.swap(qreg[i], qreg[n - i - 1])

    for j in range(n - 1, -1, -1):
        for m in range(n - 1, j, -1):
            angle = -math.pi / (2 ** (m - j))
            circ.cp(angle, qreg[m], qreg[j])
        circ.h(qreg[j])


def n_hadamard(circ, qreg, n):
    """Apply H to the first n qubits in qreg."""
    for i in range(n):
        circ.h(qreg[i])


def build_state_vector(circ, inp, qreg):
    """Prepare computational basis state from binary string inp."""
    for i, bit in enumerate(inp):
        if bit == "1":
            circ.x(qreg[i])


# Parameters
nancilla = 3
theta = 0.78

# Registers
q = QuantumRegister(nancilla, "q")
s = QuantumRegister(1, "s")
c = ClassicalRegister(nancilla, "c")

# Circuit
qpe = QuantumCircuit(q, s, c)

# Prepare eigenstate |1> of the phase unitary
build_state_vector(qpe, "1", s)

# Hadamards on ancilla
n_hadamard(qpe, q, nancilla)

# Controlled-U^(2^k), where U|1> = exp(2πiθ)|1>
for i in range(nancilla):
    power = 2 ** (nancilla - i - 1)
    angle = 2 * math.pi * theta * power
    qpe.cp(angle, q[i], s[0])

# Inverse QFT
qft_dagger(qpe, q, nancilla)

# Measurement
qpe.measure(q, c)

# Simulate
backend = AerSimulator()
t_qpe = transpile(qpe, backend)
shots = 1000
result = backend.run(t_qpe, shots=shots).result()
answer = result.get_counts()

print(qpe.draw(output="text"))
print(answer)


    transpiled = transpile(circuit, backend)
    result = backend.run(transpiled, shots=...).result()