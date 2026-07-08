
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# build circuit
qc = QuantumCircuit(1)
qc.x(0)                         # apply X to qubit 0
qc.delay(1, 0, unit='us')      # insert a 1 microsecond delay on qubit 0
qc.rx(3.1416, 0)                # apply RX(pi) to qubit 0

# simulate with AerSimulator in statevector mode
sim = AerSimulator(method='statevector')
job = sim.run(qc)
result = job.result()

# get and print statevector
state = result.get_statevector(qc)
print(state)
