
from qiskit import Aer, execute, QuantumCircuit

if __name__ == "__main__":
    backend = Aer.get_backend('qasm_simulator')       # use qasm_simulator for counts
    qc = QuantumCircuit(2, 2)                         # only construct once
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    result = execute(qc, backend, shots=100).result() # pass shots explicitly
    print(result.get_counts(qc))
