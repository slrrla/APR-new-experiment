
from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

def IQFT(circuit, qin, n):
    # swap mirror qubits
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])
    # inverse QFT core
    for i in range(n):
        circuit.h(qin[i])
        for j in range(i + 1, n):
            # use cp (controlled phase) instead of cu1
            circuit.cp(-pi / (2 ** (j - i)), qin[j], qin[i])

n = 3
qin = QuantumRegister(n)
cr = ClassicalRegister(n)
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

circuit.h(qin)
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

IQFT(circuit, qin, n)
circuit.measure(qin, cr)

backend = Aer.get_backend("aer_simulator")   # or "qasm_simulator" depending on your Aer version
result = execute(circuit, backend, shots=500).result()
counts = result.get_counts()
print(counts)
