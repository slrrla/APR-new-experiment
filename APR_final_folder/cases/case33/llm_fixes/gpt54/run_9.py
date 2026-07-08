qc.x(q[0]).c_if(c, 0)
  

from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# definitions
q = QuantumRegister(1, "q")
c = ClassicalRegister(2, "c")
qc = QuantumCircuit(q, c)

# build the circuit
qc.h(q[0])
qc.measure(q[0], c[0])

# Apply X if the classical register value is 0.
# At this point c[1] is still 0, so this effectively checks that c[0] == 0.
qc.x(q[0]).c_if(c, 0)

qc.measure(q[0], c[1])

print(qc.draw())