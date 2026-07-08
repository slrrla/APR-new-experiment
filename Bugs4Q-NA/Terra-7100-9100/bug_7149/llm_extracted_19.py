from qiskit import IBMQ, QuantumCircuit, execute
   from qiskit.circuit.random import random_circuit

   provider = IBMQ.load_account()
   backend = provider.get_backend('ibmq_qasm_simulator')
   qc = random_circuit(3, 3)

   test_job = execute(
       qc,
       backend=backend,
       shots=1024,  # Specify shots as needed
       shots_header={'test_header': 'test'}  # Use proper header or metadata approach if applicable
   )

   result = test_job.result()
   print(result.header.to_dict())