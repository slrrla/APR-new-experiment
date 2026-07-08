from qiskit import QuantumCircuit
from qiskit_aer import Aer

if __name__ == "__main__":
    backend = Aer.get_backend("aer_simulator")

    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    result = backend.run(qc, shots=100).result()
    counts = result.get_counts(qc)

    print(counts)


  Aer.get_backend("qasm_simulator")
  

  backend = Aer.get_backend("statevector_simulator")
  result = backend.run(qc_without_measurements).result()
  state = result.get_statevector()