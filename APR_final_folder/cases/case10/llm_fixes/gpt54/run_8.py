qc.p(0.24, 0)
  

from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.p(0.24, 0)

print(qc)
print(qc.decompose())


from qiskit import QuantumCircuit, transpile

qc = QuantumCircuit(1)
qc.p(0.24, 0)

tqc = transpile(qc, basis_gates=["u", "cx"])
print(tqc)


  from qiskit import QuantumCircuit