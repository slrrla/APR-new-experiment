from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

qc.x(qr[0])
qc.measure(qr[0], cr1[2])   # store value 1 into bit 2, making cr1 = 0100 = 4
qc.x(qr[0]).c_if(cr1, 4)
qc.measure(qr[0], cr0[0])

backend = AerSimulator()
pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
tqc = pm.run(qc)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()

print(counts)
