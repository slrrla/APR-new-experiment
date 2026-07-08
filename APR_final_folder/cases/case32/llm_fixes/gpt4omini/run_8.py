from qiskit import QuantumCircuit
   from qiskit.circuit.quantumregister import QuantumRegister
   from qiskit.circuit.classicalregister import ClassicalRegister
   from qiskit import Aer, execute

   def apply_measurement(circ):
       c = ClassicalRegister(len(circ.qubits), 'c')
       circ.add_register(c)  # Add classical register to the circuit
       circ.barrier()  # Optional barrier for clarity
       circ.measure(circ.qubits, c)  # Measure the qubits into the classical register
       return circ

   qr = QuantumRegister(4)
   circ = QuantumCircuit(qr)
   for i in range(4):
       for j in range(i + 1, 4):
           circ.cx(i, j)

   qc = apply_measurement(circ)
   circuits = [qc] * 3  # Fixing list comprehension for repeated circuits
   num_shots = int(1e6)

   backend = Aer.get_backend('qasm_simulator')
   backend_options = {'method': 'automatic', 'max_parallel_threads': 1, 'max_parallel_experiments': 1, 'max_parallel_shots': 1}
   noiseless_qasm_result = execute(circuits, backend, shots=num_shots, backend_options=backend_options).result()
   print(noiseless_qasm_result)

   backend_options['max_parallel_experiments'] = 3
   noiseless_qasm_result = execute(circuits, backend, shots=num_shots, backend_options=backend_options).result()
   print(noiseless_qasm_result)