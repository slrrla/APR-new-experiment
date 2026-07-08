
from qiskit import Aer, execute, QuantumCircuit

if __name__ == "__main__":
    backend = Aer.get_backend('qasm_simulator')    # sampling backend
    qc = QuantumCircuit(2, 2)                      # create circuit once
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    job = execute(qc, backend=backend, shots=100) # specify shots
    result = job.result()
    print(result.get_counts())                     # prints counts
