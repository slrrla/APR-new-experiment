
from qiskit import QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

if __name__ == "__main__":
    backend = AerSimulator()               # qasm-style simulator that supports shots/counts
    qc = QuantumCircuit(2, 2)              # create circuit once
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    result = execute(qc, backend, shots=100).result()
    print(result.get_counts())             # get_counts() returns the counts dictionary
