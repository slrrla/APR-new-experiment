
from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

c1 = QuantumCircuit(3)
c1.cx(0, 2)                        # use cx (canonical name)
coupling_map = CouplingMap([[0, 1], [1, 2]])
c2 = transpile(c1, coupling_map=coupling_map)

# Inspect the layout produced by the transpiler:
# For modern Terra, the layout is available as c2.layout (Layout object) or as the private attribute c2._layout.
layout = getattr(c2, "layout", None) or getattr(c2, "_layout", None)
print("layout object:", layout)
# If there is a Layout, you can inspect mappings
if layout is not None:
    try:
        print("physical bits:", layout.get_physical_bits())
        print("virtual bits:", layout.get_virtual_bits())
    except Exception:
        # depending on Terra version the API differs; fallback to printing repr
        print(repr(layout))
else:
    print("No layout attached to the circuit.")
