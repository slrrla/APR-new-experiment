from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

def IQFT(circuit, qin, n):
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])

    for i in range(n):
        for j in range(i + 1, n):
            circuit.cp(-pi / (2 ** (j - i)), qin[j], qin[i])
        circuit.h(qin[i])

n = 3
qin = QuantumRegister(n, "q")
cr = ClassicalRegister(n, "c")
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

circuit.h(qin)
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

IQFT(circuit, qin, n)
circuit.measure(qin, cr)

# Preferred simulator path for modern Qiskit
try:
    from qiskit_aer import AerSimulator
    backend = AerSimulator()
    result = backend.run(circuit, shots=500).result()
except ImportError:
    # Fallback for older Qiskit installations
    from qiskit import BasicAer, execute
    backend = BasicAer.get_backend("qasm_simulator")
    result = execute(circuit, backend, shots=500).result()

counts = result.get_counts(circuit)
print(counts)
