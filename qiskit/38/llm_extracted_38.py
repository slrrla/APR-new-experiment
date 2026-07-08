from qiskit import QuantumCircuit, Aer, execute

   q1 = QuantumCircuit(2)
   q1.h(0)  # Apply Hadamard gate
   q1.cx(0, 1)  # Apply CNOT gate
   q1.save_statevector()  # Save the final state after the gates

   # Execute the circuit and retrieve the statevector
   job = execute(q1, backend=Aer.get_backend('aer_simulator'))
   statevectors = job.result().get_statevector(q1)  # Specify the circuit to retrieve the statevector
