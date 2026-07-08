from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# Backend import differs by Qiskit version; try modern Aer first.
try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer

# Execution API differs by version; use transpile + backend.run if available.
try:
    from qiskit import transpile
    use_backend_run = True
except ImportError:
    from qiskit import execute
    use_backend_run = False

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

# Prepare |1>
qc.x(qr[0])

# Store the qubit value into cr1[2], so cr1 == 4 (binary 0100) when q == 1
qc.measure(qr[0], cr1[2])

# Re-prepare the qubit for the conditional action
qc.x(qr[0])

# Apply X conditioned on cr1 == 4
inst = qc.x(qr[0])
try:
    inst.c_if(cr1, 4)
except AttributeError:
    # For newer Qiskit versions where c_if on InstructionSet may not be available,
    # build explicit classical control with if_test if supported.
    with qc.if_test((cr1, 4)):
        qc.x(qr[0])

# Measure final state into c0[0]
qc.measure(qr[0], cr0[0])

backend = Aer.get_backend("qasm_simulator")

if use_backend_run:
    tqc = transpile(qc, backend)
    result = backend.run(tqc, shots=1024).result()
else:
    result = execute(qc, backend, shots=1024).result()

counts = result.get_counts()
print(counts)