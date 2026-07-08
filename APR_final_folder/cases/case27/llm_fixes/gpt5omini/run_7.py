
from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, BasicAer, execute

def IQFT(circuit, qin, n):
    # swap qubits (mirror)
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])
    # apply controlled rotations then H for each qubit
    for j in range(n):
        for k in range(j):                         # k < j
            angle = -pi / (2 ** (j - k))           # controlled phase angle
            circuit.cu1(angle, qin[j], qin[k])    # control = qin[j], target = qin[k]
        circuit.h(qin[j])

# build small example circuit
n = 3
qin = QuantumRegister(n)
cr = ClassicalRegister(n)
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# prepare some state
circuit.h(qin)        # apply H to all qubits
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

# apply corrected IQFT
IQFT(circuit, qin, n)
circuit.measure(qin, cr)

backend = BasicAer.get_backend("qasm_simulator")
result = execute(circuit, backend, shots=500).result()
counts = result.get_counts(circuit)
print(counts)
