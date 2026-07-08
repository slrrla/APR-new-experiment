from qiskit import QuantumCircuit, IBMQ, transpile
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

# First transpile to backend basis/layout
circ_t = transpile(circ, backend=backend)

# Build a valid DD pass manager
durations = InstructionDurations.from_backend(backend)
dd_sequence = [XGate(), XGate()]
spacing = [1.0, 1.0, 1.0]  # valid spacing pattern for 2-pulse sequence

pm = PassManager()
pm.append(ALAPSchedule(durations))
pm.append(DynamicalDecoupling(durations=durations, dd_sequence=dd_sequence, spacing=spacing))

# Run DD insertion on the scheduled circuit
circ_dd = pm.run(circ_t)

# Re-transpile if needed for backend execution compatibility
circ_dd = transpile(circ_dd, backend=backend)

# Submit job
job = backend.run(circ_dd, shots=10)
print(job.job_id())