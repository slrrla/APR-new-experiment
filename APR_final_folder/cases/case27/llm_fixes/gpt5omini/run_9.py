
from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

def IQFT(circuit, qin, n):
    # swap qubits to reverse order
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])
    # apply inverse QFT rotations
    for i in range(n):
        circuit.h(qin[i])
        for j in range(i + 1, n):
            angle = -pi / (2 ** (j - i))
            # use controlled phase gate cp(control_phase, control, target)
            circuit.cp(angle, qin[j], qin[i])

n = 3
qin = QuantumRegister(n)
cr = ClassicalRegister(n)
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# state preparation (example)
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
