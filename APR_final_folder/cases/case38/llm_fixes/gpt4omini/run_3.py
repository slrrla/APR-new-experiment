from qiskit import QuantumCircuit, Aer, execute

q1 = QuantumCircuit(2)
q1.h(0)
q1.cx(0, 1)
q1.measure_all()  # Add measurement to retrieve the state

# Execute the circuit
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
result = job.result()

# Retrieve the statevector (note that it will be in terms of measurement results)
counts = result.get_counts(q1)
print(counts)