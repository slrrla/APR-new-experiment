from qiskit import QuantumCircuit, Aer, execute

q1 = QuantumCircuit(2)
q1.h(0)
q1.cx(0, 1)
q1.save_statevector(label='state')  # Save the final statevector

# Execute the circuit
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
result = job.result()

# Retrieve the statevector from the result
statevector = result.get_statevector(label='state')
print(statevector)