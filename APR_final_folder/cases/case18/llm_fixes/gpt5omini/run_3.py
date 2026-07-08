
from qiskit import QuantumCircuit, Aer, transpile

if __name__ == "__main__":
    backend = Aer.get_backend('qasm_simulator')   # shot-based simulator
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    # Transpile for the backend and run with shots
    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=100)
    result = job.result()
    print(result.get_counts())  # returns a histogram like {'00':~50, '11':~50}
