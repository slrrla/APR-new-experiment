from qiskit import QuantumCircuit, Aer, execute

   backend = Aer.get_backend('qasm_simulator')  # Correcting the backend name

   qasm = '''OPENQASM 2.0;
   include "qelib1.inc";
   qreg q[1];
   creg c[1];
   measure q -> c;'''
   
   qc = QuantumCircuit.from_qasm_str(qasm)  # Using from_qasm_str directly on QuantumCircuit

   print(qc.qasm())  # Printing the QASM representation

   # Optional: Executing the circuit (if needed)
   # job = execute(qc, backend, shots=1024)
   # result = job.result()
   # counts = result.get_counts()
   # print(counts)