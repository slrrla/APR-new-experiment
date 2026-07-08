from qiskit import QuantumCircuit, transpile, execute, IBMQ
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate

IBMQ.load_account()
provider = IBMQ.get_provider(hub='ibm-q-internal', group='performance', project='demos')
backend = provider.get_backend('ibmq_mumbai')

circ = QuantumCircuit(4)
circ.cx(0, 1)
circ.cx(2, 3)
circ.h(0)
circ.cx(1, 2)
circ.measure_all()

# First fully transpile to the backend basis without scheduling.
circ_t = transpile(circ, backend=backend, scheduling_method=None)

# Then schedule and apply dynamical decoupling.
durations = InstructionDurations.from_backend(backend)
dd_sequence = [XGate(), XGate()]

pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(durations, dd_sequence)
])

circuits = pm.run(circ_t)

job = execute(circuits, backend=backend, shots=10)
print(job.job_id())