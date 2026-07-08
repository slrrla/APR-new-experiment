from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

def iqft(circuit, qin, n):
    # Reverse qubit order
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])

    # Apply inverse QFT
    for i in range(n):
        circuit.h(qin[i])
        for j in range(i + 1, n):
            circuit.cp(-pi / (2 ** (j - i)), qin[j], qin[i])

n = 3
qin = QuantumRegister(n, "q")
cr = ClassicalRegister(n, "c")
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# State preparation
circuit.h(qin[0])
circuit.h(qin[1])
circuit.h(qin[2])
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

iqft(circuit, qin, n)
circuit.measure(qin, cr)

backend = Aer.get_backend("qasm_simulator")
tqc = transpile(circuit, backend)
result = backend.run(tqc, shots=500).result()
counts = result.get_counts()

print(counts)
