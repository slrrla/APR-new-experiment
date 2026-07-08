from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling

# Legacy provider API for the stated Terra version
from qiskit import IBMQ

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

# Transpile WITHOUT scheduling first
circ_t = transpile(
    circ,
    backend=backend,
    scheduling_method=None,
    optimization_level=1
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
        dd_sequence=dd_sequence,
        qubits=[0, 1, 2, 3]
    )
])

circ_dd = pm.run(circ_t)

# Submit job directly
job = backend.run(circ_dd, shots=10)
result = job.result()
print(result.get_counts())