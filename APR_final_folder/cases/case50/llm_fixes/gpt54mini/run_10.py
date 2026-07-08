from qiskit import QuantumCircuit, IBMQ, execute
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate

# Load IBMQ account and backend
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

# Transpile without scheduling first
circ_t = transpile(circ, backend=backend, scheduling_method=None)

# Get backend instruction durations
durations = InstructionDurations.from_backend(backend)

# Use a valid DD sequence
dd_sequence = [XGate(), XGate()]

# Schedule once, then apply DD
pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(durations, dd_sequence)
])

circ_dd = pm.run(circ_t)

# Run on backend
job = execute(circ_dd, backend=backend, shots=10)
print(job.job_id())