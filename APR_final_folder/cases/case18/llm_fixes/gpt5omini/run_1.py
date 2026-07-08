
from qiskit import Aer, QuantumCircuit, execute

if __name__ == "__main__":
    backend = Aer.get_backend('qasm_simulator')        # sampling backend
    qc = QuantumCircuit(2, 2)                         # single construction
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    result = execute(qc, backend, shots=100).result() # specify shots
    print(result.get_counts())
