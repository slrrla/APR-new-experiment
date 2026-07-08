from qiskit import *

if __name__ == "__main__":
    backend = Aer.get_backend('statevector_simulator')
    qc = QuantumCircuit(2, 2)  # Only instantiate once
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    result = execute(qc, backend, shots=100).result()  # Specify shots parameter correctly
    print(result.get_counts(qc))