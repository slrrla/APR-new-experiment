from qiskit import QuantumCircuit, transpile, execute, IBMQ
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate

# Load backend
IBMQ.load_account()
provider = IBMQ.get_provider(hub='ibm-q-internal', group='performance', project='demos')
backend = provider.get_backend('ibmq_mumbai')

# Build circuit
circ = QuantumCircuit(4)
circ.cx(0, 1)
circ.cx(2, 3)
circ.h(0)
circ.cx(1, 2)
circ.measure_all()

# Get backend durations
durations = InstructionDurations.from_backend(backend)

# Transpile WITHOUT scheduling first
circ_t = transpile(circ, backend=backend)

# Apply scheduling once, then dynamical decoupling
dd_sequence = [XGate(), XGate()]
pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(durations, dd_sequence)
])

circ_dd = pm.run(circ_t)

# Run on backend
job = execute(circ_dd, backend=backend, shots=10)
result = job.result()
print(result.get_counts())