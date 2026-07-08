
from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

# build circuit with current API
c1 = QuantumCircuit(3)
c1.cx(0, 2)

# define coupling map and force routing
coupling_map = CouplingMap([[0, 1], [1, 2]])
c2 = transpile(c1,
               coupling_map=coupling_map,
               optimization_level=1,    # ensure routing passes run
               routing_method='sabre')  # pick a routing method

# In recent Terra versions the final layout is on the private _layout
print(c2._layout.final_layout is not None)  # should print False->True depending on mapping
