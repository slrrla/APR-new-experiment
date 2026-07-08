
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

# first unconditional X
qc.x(qr[0])

# create an X gate instruction, make it conditional on cr1 == 4, then append
x_inst = XGate()
x_inst.c_if(cr1, 4)
qc.append(x_inst, [qr[0]], [])

# measure qubit 0 into the first bit of cr0
qc.measure(qr[0], cr0[0])

backend = Aer.get_backend('qasm_simulator')
counts = execute(qc, backend, shots=1024).result().get_counts()
print(counts)
