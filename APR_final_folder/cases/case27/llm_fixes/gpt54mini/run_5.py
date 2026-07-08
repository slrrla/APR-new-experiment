from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

def IQFT(circuit, qin, n):
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])

    for i in range(n):
        circuit.h(qin[i])
        for j in range(i + 1, n):
            circuit.cp(-pi / (2 ** (j - i)), qin[j], qin[i])

n = 3
qin = QuantumRegister(n, "q")
cr = ClassicalRegister(n, "c")
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

for q in qin:
    circuit.h(q)

circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

IQFT(circuit, qin, n)
circuit.measure(qin, cr)

backend = AerSimulator()
compiled = transpile(circuit, backend)
result = backend.run(compiled, shots=500).result()
counts = result.get_counts()
print(counts)
