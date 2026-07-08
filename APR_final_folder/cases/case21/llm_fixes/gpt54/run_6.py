qc.measure(0, 0)
qc.measure(1, 1)
qc.cx(1, 2)
qc.cz(0, 2)


job = backend.run(qc, shots=1, memory=True).result()
...
qc.measure(2, 2)


from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qiskit_aer import Aer

# Create registers
q = QuantumRegister(3, "q")
c = ClassicalRegister(3, "c")
qc = QuantumCircuit(q, c)

# Prepare the state to teleport: |1> on q0
qc.x(q[0])
qc.barrier()

# Create Bell pair between q1 and q2
qc.h(q[1])
qc.cx(q[1], q[2])
qc.barrier()

# Bell measurement on q0 and q1
qc.cx(q[0], q[1])
qc.h(q[0])
qc.barrier()

# Measure sender qubits
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

# Classical feed-forward corrections on q2
qc.x(q[2]).c_if(c[1], 1)
qc.z(q[2]).c_if(c[0], 1)

# Measure receiver qubit
qc.measure(q[2], c[2])

# Run
backend = Aer.get_backend("qasm_simulator")
job = backend.run(qc, shots=1, memory=True)
result = job.result()

print(result.get_memory()[0])
print(qc.draw())