from qiskit import IBMQ, QuantumCircuit, transpile
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate

# Load account/provider/backend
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

# First transpile to the target backend without scheduling in transpile
circ_t = transpile(
    circ,
    backend=backend,
    scheduling_method=None
)

# Backend instruction durations
durations = InstructionDurations.from_backend(backend)

# Valid DD sequence
dd_sequence = [XGate(), XGate()]

# Schedule + DD insertion
pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(
        durations=durations,
        dd_sequence=dd_sequence,
        qubits=None
        # Do not pass spacing=[]; omit it unless providing a valid spacing tuple/list
    ),
])

circ_dd = pm.run(circ_t)

# Submit job directly to backend
job = backend.run(circ_dd, shots=10)
result = job.result()

print(result.get_counts())