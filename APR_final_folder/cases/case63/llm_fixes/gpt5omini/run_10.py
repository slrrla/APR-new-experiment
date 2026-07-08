
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

# Prepare the qubit in |1> and measure into cr1[0]
qc.x(qr[0])
qc.measure(qr[0], cr1[0])

# reset the qubit so we can reuse it for the conditional operation
qc.reset(qr[0])

# Apply X conditionally on the value of cr1 (for example if cr1 == 1)
qc.x(qr[0]).c_if(cr1, 1)

# Final measurement into cr0[0]
qc.measure(qr[0], cr0[0])

backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1024)
counts = job.result().get_counts()
print(counts)
