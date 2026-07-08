
from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

def IQFT(circuit, qin, n):
    # reverse qubit order
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])
    # apply controlled-phase rotations then H for each qubit
    for j in range(n):
        for m in range(j):
            angle = -pi / (2 ** (j - m))
            circuit.cp(angle, qin[j], qin[m])  # control = qin[j], target = qin[m]
        circuit.h(qin[j])

n = 3
qin = QuantumRegister(n)
cr = ClassicalRegister(n)
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# example state preparation (same as original)
circuit.h(qin)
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
