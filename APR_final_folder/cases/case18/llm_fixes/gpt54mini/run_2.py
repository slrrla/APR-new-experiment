from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

if __name__ == "__main__":
    backend = Aer.get_backend("qasm_simulator")

    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    compiled = transpile(qc, backend)
    result = backend.run(compiled, shots=100).result()

    print(result.get_counts())
