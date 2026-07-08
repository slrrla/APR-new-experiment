from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qr = QuantumRegister(n_qubits, "q")
    cr = ClassicalRegister(n_qubits, "c")
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = Aer.get_backend("qasm_simulator")

# Transpile each circuit for the target backend
transpiled_circuits = [transpile(qc, backend) for qc in qc_list]

# Run each circuit and collect results
job_list = [backend.run(circuit, shots=1024) for circuit in transpiled_circuits]

for job in job_list:
    result = job.result()
    print(result.get_counts())


  result = backend.run(transpile(qc_list, backend), shots=1024).result()
  for i in range(len(qc_list)):
      print(result.get_counts(i))