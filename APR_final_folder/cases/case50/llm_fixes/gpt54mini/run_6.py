from qiskit import QuantumCircuit, execute, IBMQ
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate

# Load backend
IBMQ.load_account()
provider = IBMQ.get_provider(hub='ibm-q-internal', group='performance', project='demos')
realbackend = provider.get_backend('ibmq_mumbai')

# Build circuit
circ = QuantumCircuit(4)
circ.cx(0, 1)
circ.cx(2, 3)
circ.h(0)
circ.cx(1, 2)
circ.measure_all()

# Get backend durations
durations = InstructionDurations.from_backend(realbackend)

# Build DD sequence
dd_sequence = [XGate(), XGate()]

# Apply scheduling + dynamical decoupling in one pass manager
pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(durations, dd_sequence)
])

# Run passes on the unscheduled circuit
circuits = pm.run(circ)

# Execute on backend
job = execute(circuits, realbackend, shots=10)
print(job.job_id())