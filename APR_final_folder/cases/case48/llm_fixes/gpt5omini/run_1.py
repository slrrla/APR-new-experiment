

import qiskit
from qiskit import transpile, schedule as build_schedule
from qiskit.test.mock import FakeAlmaden
from qiskit import QuantumCircuit
from qiskit.pulse import DriveChannel
from qiskit.compiler import assemble
from qiskit.qobj.utils import MeasLevel, MeasReturnType

# The pulse simulator and system model helpers
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel

# --- backend (mock) ---
backend = FakeAlmaden()
print("Backend hamiltonian:", backend.configuration().hamiltonian)

# build a small circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# --- FIX: transpile for the backend before scheduling ---
transpiled = transpile(circ, backend=backend)

# now create the schedule from the transpiled circuit
schedule = build_schedule(transpiled, backend=backend, method="as_late_as_possible")

# create pulse simulator and system model
backend_sim = PulseSimulator()
fakealmaden_model = PulseSystemModel.from_backend(backend)

# --- FIX: use typed measurement enums and pass system model by keyword ---
qobj = assemble(schedule,
                backend=backend_sim,
                meas_level=MeasLevel.KERNELED,            # corresponds to 1
                meas_return=MeasReturnType.AVERAGE,       # prefer enum over 'avg'
                shots=1)

sim_result = backend_sim.run(qobj, pulse_system_model=fakealmaden_model).result()
print(sim_result)
