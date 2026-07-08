circuit.cp(-pi / pow(2, j - i), j, i)


  circuit.cp(theta, qin[j], qin[i])
  

  h(qin[i])
  for j in ...
      cp(...)
  

from math import pi
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator


def iqft(circuit, qin, n):
    # Reverse qubit order
    for i in range(n // 2):
        circuit.swap(qin[i], qin[n - 1 - i])

    # Apply inverse QFT
    for i in range(n):
        for j in range(i + 1, n):
            circuit.cp(-pi / (2 ** (j - i)), qin[j], qin[i])
        circuit.h(qin[i])


n = 3
qin = QuantumRegister(n, "q")
cr = ClassicalRegister(n, "c")
circuit = QuantumCircuit(qin, cr, name="Inverse_Quantum_Fourier_Transform")

# State preparation
circuit.h(qin)
circuit.z(qin[2])
circuit.s(qin[1])
circuit.z(qin[0])
circuit.t(qin[0])

# IQFT
iqft(circuit, qin, n)

# Measurement
circuit.measure(qin, cr)

# Simulate
backend = AerSimulator()
result = backend.run(circuit, shots=500).result()
counts = result.get_counts(circuit)

print(counts)


    backend = AerSimulator()
    result = backend.run(circuit, shots=500).result()
    

  qin[j], qin[i]