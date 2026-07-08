
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate
from qiskit import QuantumCircuit, transpile, execute, IBMQ

IBMQ.load_account()
provider = IBMQ.get_provider(hub='ibm-q-internal', group='performance', project='demos')
realbackend = provider.get_backend('ibmq_mumbai')

circ = QuantumCircuit(4)
circ.cx(0, 1)
circ.cx(2, 3)
circ.h(0)
circ.cx(1, 2)
circ.measure_all()

# Get durations from the real backend
durations = InstructionDurations.from_backend(realbackend)

# Dynamical decoupling sequence
dd_sequence = [XGate()] * 2

# Do NOT schedule during transpile; apply DD first, then schedule
circ_t = transpile(circ, backend=realbackend)  # remove scheduling_method argument

pm = PassManager([
    DynamicalDecoupling(durations, dd_sequence, qubits=None, spacing=None),
    ALAPSchedule(durations),
])

circ_with_dd_and_schedule = pm.run(circ_t)
job = execute(circ_with_dd_and_schedule, realbackend, shots=10)
