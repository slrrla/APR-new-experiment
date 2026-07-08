
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(1, "c0")   # measurement register: 1 bit
cr1 = ClassicalRegister(4, "c1")   # classical register used in condition
qc = QuantumCircuit(qr, cr0, cr1)

# unconditional X
qc.x(qr[0])

# create an X instruction, attach a classical condition, then append it
x_inst = XGate().c_if(cr1, 4)
qc.append(x_inst, [qr[0]], [])

# measure the qubit into the 1-bit classical register
qc.measure(qr[0], cr0[0])

backend = Aer.get_backend('qasm_simulator')
result = execute(qc, backend, shots=1024).result()
print(result.get_counts())
