from qiskit import QuantumCircuit, Aer, execute

q1 = QuantumCircuit(2)
q1.h(0)
q1.cx(0, 1)

# Use a measurement to get the results
q1.measure_all()

# Execute the circuit to retrieve the results
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
result = job.result()

# Get the statevector
statevector = result.get_statevector(q1)

print(statevector)