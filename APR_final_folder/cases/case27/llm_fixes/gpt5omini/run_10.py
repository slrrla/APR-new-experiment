
from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

def IQFT(circuit, qin, n):
    # swap qubits (mirror)
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])
    # for each qubit j, apply controlled rotations from qubits with higher index (controls)
    for j in range(n):
        for k in range(j):
            # control = j, target = k, angle = -pi / 2**(j-k)
            circuit.cu1(-pi / (2 ** (j - k)), qin[j], qin[k])
        circuit.h(qin[j])

# build circuit
n = 3
qin = QuantumRegister(n)
cr = ClassicalRegister(n)
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# prepare some test state (kept as in original)
circuit.h(qin)          # apply H to all qubits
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
