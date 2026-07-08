from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate
from qiskit.providers.ibmq import IBMQ

# Load backend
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

# First transpile to backend basis/coupling map, but do NOT schedule here
circ_t = transpile(circ, backend=backend)

# Backend timing data
durations = InstructionDurations.from_backend(backend)

# Use a valid DD sequence and let Qiskit choose spacing automatically
dd_sequence = [XGate(), XGate()]

# Schedule + DD insertion
pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(
        durations=durations,
        dd_sequence=dd_sequence,
        qubits=None,
        spacing=None,   # let the pass compute valid spacing
    ),
])

circ_dd = pm.run(circ_t)

# Submit directly via backend.run for this Terra-era workflow
job = backend.run(circ_dd, shots=10)
result = job.result()
print(result.get_counts())