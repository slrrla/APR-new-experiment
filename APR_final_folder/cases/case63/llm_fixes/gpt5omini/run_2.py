
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
ref = QuantumCircuit(qr, cr0, cr1)

# unconditional X
ref.x(qr[0])

# create an X gate instruction, apply a classical condition to it, and append it
cond_x = XGate().c_if(cr1, 4)   # condition on cr1 == 4 (integer in [0, 2**len(cr1)-1])
ref.append(cond_x, [qr[0]], [])

# measure to cr0[0]
ref.measure(qr[0], cr0[0])

backend = Aer.get_backend('qasm_simulator')
counts = execute(ref, backend).result().get_counts()
print(counts)
