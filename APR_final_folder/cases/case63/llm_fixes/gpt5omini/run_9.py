
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer
from qiskit.circuit.library.standard_gates import XGate

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
ref = QuantumCircuit(qr, cr0, cr1)

# unconditional X
ref.x(qr[0])

# build an X instruction, attach the classical condition, then append it
x_inst = XGate().to_instruction()
x_inst.c_if(cr1, 4)
ref.append(x_inst, [qr[0]], [])

# measurement
ref.measure(qr[0], cr0[0])

backend = Aer.get_backend('qasm_simulator')
job = execute(ref, backend)
counts = job.result().get_counts()
print(counts)
