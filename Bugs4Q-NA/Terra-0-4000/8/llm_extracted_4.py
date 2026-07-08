from qiskit import QuantumRegister, QuantumCircuit, execute, Aer

q = QuantumRegister(1) 
qc = QuantumCircuit(q)
qc.h(q[0])  # Adding a quantum operation (Hadamard gate)
qc.measure_all()  # Adding measurement to retrieve the result
backend = Aer.get_backend('statevector_simulator')  # Correct backend
job = execute(qc, backend=backend)
result = job.result()
data = result.get_counts(qc)  # Get measurement result counts
print(data)