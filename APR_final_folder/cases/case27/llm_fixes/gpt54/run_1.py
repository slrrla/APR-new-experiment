from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def iqft(circuit, qin, n):
    # Bit-reversal swaps
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])

    # Inverse QFT
    for i in range(n):
        for j in range(i + 1, n):
            circuit.cp(-pi / (2 ** (j - i)), qin[j], qin[i])
        circuit.h(qin[i])

n = 3
qin = QuantumRegister(n, "q")
cr = ClassicalRegister(n, "c")
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

circuit.h(qin)
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

iqft(circuit, qin, n)
circuit.measure(qin, cr)

backend = AerSimulator()
tcircuit = transpile(circuit, backend)
result = backend.run(tcircuit, shots=500).result()
counts = result.get_counts()

print(counts)
