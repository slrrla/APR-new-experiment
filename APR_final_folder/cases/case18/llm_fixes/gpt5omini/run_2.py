from qiskit import Aer, QuantumCircuit, execute

if __name__ == "__main__":
    backend = Aer.get_backend('qasm_simulator')   # use qasm simulator for measurement sampling
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    result = execute(qc, backend, shots=100).result()
    print(result.get_counts())   # prints sampled counts
