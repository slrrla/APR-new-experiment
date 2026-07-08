from qiskit import QuantumCircuit
from qiskit_aer import Aer

if __name__ == "__main__":
    backend = Aer.get_backend("qasm_simulator")

    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    result = backend.run(qc, shots=100).result()
    print(result.get_counts(qc))


  from qiskit import QuantumCircuit
  from qiskit_aer import AerSimulator

  qc = QuantumCircuit(2, 2)
  qc.h(0)
  qc.cx(0, 1)
  qc.measure([0, 1], [0, 1])

  sim = AerSimulator()
  result = sim.run(qc, shots=100).result()
  print(result.get_counts(qc))