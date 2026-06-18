from qiskit import Aer, execute, QuantumCircuit

if __name__ == "__main__":
    backend = Aer.get_backend('qasm_simulator')  # Correct simulator for measurements
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    # Execute the circuit and specify number of shots correctly
    result = execute(qc, backend, shots=100).result()  # Fix: shot parameter passed correctly
    print(result.get_counts(qc))
