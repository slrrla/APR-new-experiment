from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.providers.ibmq import IBMQ

# Load provider/backend
IBMQ.load_account()
provider = IBMQ.get_provider(hub='ibm-q-internal', group='performance', project='demos')
backend = provider.get_backend('ibmq_mumbai')

# Build circuit
circ = QuantumCircuit(4, 4)
circ.cx(0, 1)
circ.cx(2, 3)
circ.h(0)
circ.cx(1, 2)
circ.measure(range(4), range(4))

# Transpile to backend basis/layout only; do not schedule here
circ_t = transpile(
    circ,
    backend=backend,
    scheduling_method=None
)

# Backend timing information
durations = InstructionDurations.from_backend(backend)

# DD sequence
dd_sequence = [XGate(), XGate()]

# Schedule once, then apply DD
pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(
        durations=durations,
        dd_sequence=dd_sequence
    )
])

circ_dd = pm.run(circ_t)

# Run directly on backend
job = backend.run(circ_dd, shots=10)
result = job.result()
print(result.get_counts())