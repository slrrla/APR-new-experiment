from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
   from qiskit_aer import Aer
   import numpy as np

   qreg = QuantumRegister(4)
   creg = ClassicalRegister(4)
   qc = QuantumCircuit(qreg, creg)

   qc.crx(np.pi/2, 2, 0)

   for _ in range(3):  # Corrected for-loop
       qc.cx(2, 0)

   qc.measure(qreg[0], creg[0])
   qc.measure(qreg[1], creg[1])
   qc.measure(qreg[2], creg[2])
   qc.measure(qreg[3], creg[3])

   simulator = Aer.get_backend("aer_simulator")

   # Skipping PassManager execution to avoid removing essential gates
   # compiled_circuit = transpile(qc, backend=simulator)

   compiled_circuit = transpile(qc, backend=simulator)

   job = simulator.run(compiled_circuit, shots=10000)
   result = job.result().get_counts()
   print(result)