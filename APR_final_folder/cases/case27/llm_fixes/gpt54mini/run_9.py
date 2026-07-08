circuit.cp(-pi / pow(2, j - i), j, i)


circuit.cp(-pi / pow(2, j - i), qin[j], qin[i])


circuit.cp(-pi / pow(2, j - i), j, i)


from math import pi, pow
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

def IQFT(circuit, qin, n):
    # Reverse qubit order
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])

    # Apply inverse QFT
    for i in range(n):
        circuit.h(qin[i])
        for j in range(i + 1, n):
            circuit.cp(-pi / pow(2, j - i), qin[j], qin[i])

n = 3
qin = QuantumRegister(n, name="q")
cr = ClassicalRegister(n, name="c")
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

circuit.h(qin)
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

IQFT(circuit, qin, n)
circuit.measure(qin, cr)

backend = AerSimulator()
result = backend.run(circuit, shots=500).result()

counts = result.get_counts(circuit)
print(counts)