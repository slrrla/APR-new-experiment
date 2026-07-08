
from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

def IQFT(circuit, qin, n):
    # swap qubits
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])
    # inverse QFT: H on each qubit and controlled-phase rotations
    for i in range(n):
        circuit.h(qin[i])
        for j in range(i + 1, n):
            # use controlled-phase (cp) gate; angle -pi / 2^(j-i)
            circuit.cp(-pi / (2 ** (j - i)), qin[j], qin[i])

n = 3
qin = QuantumRegister(n)
cr = ClassicalRegister(n)
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# prepare some state
circuit.h(qin)          # H on all qubits
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

IQFT(circuit, qin, n)
circuit.measure(qin, cr)

backend = Aer.get_backend("qasm_simulator")
result = execute(circuit, backend, shots=500).result()
counts = result.get_counts(circuit)
print(counts)
