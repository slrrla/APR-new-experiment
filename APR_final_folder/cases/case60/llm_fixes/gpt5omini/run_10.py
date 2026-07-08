from qiskit import QuantumCircuit
from qiskit.transpiler import CouplingMap, PassManager
from qiskit.transpiler.passes import StochasticSwap, ApplyLayout

c1 = QuantumCircuit(3)
c1.cx(0, 2)  # use cx alias

coupling_map = CouplingMap([[0, 1], [1, 2]])

pm = PassManager()
pm.append(StochasticSwap(coupling_map))
pm.append(ApplyLayout())

c2 = pm.run(c1)
final_layout = pm.property_set.get('final_layout', None)
print(final_layout is None)  # should be False when a final layout was produced
