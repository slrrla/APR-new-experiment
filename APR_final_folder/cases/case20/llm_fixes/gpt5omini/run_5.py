
from qiskit import QuantumCircuit, Aer, execute

# create backend (adjust name if your qiskit-aer version expects 'aer_simulator')
backend = Aer.get_backend('qasm_simulator')

# prepare a 2-qubit state (example: apply H on qubit 0)
qc = QuantumCircuit(2, 2)
qc.h(0)            # in-place; does not return a value
# print the circuit if you want to inspect it:
print(qc)

# measurement in Z basis
measure_Z = QuantumCircuit(2, 2)
measure_Z.measure([0, 1], [0, 1])

# measurement in X basis: apply H to rotate X -> Z, then measure
measure_X = QuantumCircuit(2, 2)
measure_X.h([0, 1])
measure_X.measure([0, 1], [0, 1])

# compose final circuits
test_Z = qc + measure_Z
test_X = qc + measure_X

# execute using the backend object (not a string named 'my_backend')
job = execute([test_Z, test_X], backend=backend, shots=1000)
result = job.result()

# retrieve counts for each circuit (by index)
counts_Z = result.get_counts(0)
counts_X = result.get_counts(1)

print("Z-basis counts:", counts_Z)
print("X-basis counts:", counts_X)
