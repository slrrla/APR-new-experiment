from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

def iqft(circuit, qreg, n):
    # Bit-reversal
    for i in range(n // 2):
        circuit.swap(qreg[i], qreg[n - 1 - i])

    # Inverse QFT
    for i in range(n):
        for j in range(i + 1, n):
            circuit.cp(-pi / (2 ** (j - i)), qreg[j], qreg[i])
        circuit.h(qreg[i])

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

backend = Aer.get_backend("aer_simulator")
tcircuit = transpile(circuit, backend)
result = backend.run(tcircuit, shots=500).result()
counts = result.get_counts()
print(counts)
