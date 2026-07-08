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
circ.h(0)  # Keep this line uncommented to run with the Hadamard gate
circ.cx(1, 2)
circ.measure_all()

circ_t = transpile(circ, backend=realbackend, scheduling_method="alap")
dd_sequence = [XGate()] * 2
durations = InstructionDurations.from_backend(realbackend)

# Specify qubits for dynamical decoupling and set spacing to 1
qubits = [0, 1, 2, 3]  # Apply to all qubits
spacing = [1] * len(dd_sequence)  # Default spacing between pulses

pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(durations, dd_sequence, qubits=qubits, spacing=spacing)
])
circuits = pm.run(circ_t)

job = execute(circuits, realbackend, shots=10)