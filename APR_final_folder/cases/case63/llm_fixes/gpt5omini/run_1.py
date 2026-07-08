
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
ref = QuantumCircuit(qr, cr0, cr1)

# unconditional X
ref.x(qr[0])

# create an X instruction, set classical condition, then append it
x_inst = XGate()
x_inst.c_if(cr1, 4)         # condition: apply X only if integer value of cr1 == 4
ref.append(x_inst, [qr[0]])

# measure into cr0 (as before)
ref.measure(qr[0], cr0[0])

backend = Aer.get_backend('qasm_simulator')
counts = execute(ref, backend).result().get_counts()
print(counts)
