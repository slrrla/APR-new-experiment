
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.quantum_info import Statevector

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
sv_init = Statevector.from_label('+++')        # parse the label into a Statevector
circ.initialize(sv_init, circ.qubits)          # pass a Statevector (or sv_init.data) to initialize
circ.save_statevector()
result = sim.run(circ).result()
sv = result.get_statevector(circ)
