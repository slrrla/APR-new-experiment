from qiskit import QuantumCircuit
   qc = QuantumCircuit(1)
   qc.u(0.24, 0, 0)  # u(theta, phi, lam)
   print(qc.decompose())
