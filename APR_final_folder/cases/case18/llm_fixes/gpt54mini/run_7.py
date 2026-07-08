qc = QuantumCircuit(2, 2)
  qc = QuantumCircuit(2, 2)
  

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

if __name__ == "__main__":
    backend = AerSimulator()

    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    result = backend.run(qc, shots=100).result()
    counts = result.get_counts(qc)

    print(counts)


  backend = AerSimulator(method="statevector")