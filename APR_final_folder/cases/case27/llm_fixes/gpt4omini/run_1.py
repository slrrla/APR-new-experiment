from math import pi, pow
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, BasicAer, execute

def IQFT(circuit, qin, n):
    for i in range(int(n/2)):
        circuit.swap(qin[i], qin[n - 1 - i])
    for i in range(n):
        circuit.h(qin[i])
        for j in range(i + 1, n):
            circuit.cp(-pi / pow(2, j - i), qin[i], qin[j])  # Use cp instead of cu1

n = 3
qin = QuantumRegister(n)
cr = ClassicalRegister(n)
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# Apply gates to the qubits
circuit.h(qin[0])  # Apply H gate to each qubit individually
circuit.h(qin[1])
circuit.h(qin[2])
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

IQFT(circuit, qin, n)
circuit.measure(qin, cr)

backend = BasicAer.get_backend("qasm_simulator")
result = execute(circuit, backend, shots=500).result()
counts = result.get_counts(circuit)
print(counts)