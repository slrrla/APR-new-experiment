from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer

# definitions
q = QuantumRegister(1, "q")
c = ClassicalRegister(2, "c")
qc = QuantumCircuit(q, c)

# build the circuit
qc.h(q[0])
qc.measure(q[0], c[0])

# Apply X if the first measurement bit is 0
# Preferred for modern Qiskit versions:
with qc.if_test((c[0], 0)):
    qc.x(q[0])

qc.measure(q[0], c[1])

circuit_drawer(qc, output="text")
print(qc)


  from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

  q = QuantumRegister(1, "q")
  c = ClassicalRegister(2, "c")
  qc = QuantumCircuit(q, c)

  qc.h(q[0])
  qc.measure(q[0], c[0])

  # Condition on the full register value:
  # c = [c1 c0], so after first measurement only c0 is set.
  # If c0 == 0 and c1 == 0, register value is 0.
  qc.x(q[0]).c_if(c, 0)

  qc.measure(q[0], c[1])
  print(qc)