from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate

qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

dag = circuit_to_dag(circuit)

for node in list(dag.topological_op_nodes()):
    if isinstance(node.op, ControlledGate):
        # Use the gate's decomposition/definition, if present
        if node.op.definition is None:
            raise ValueError(f"No decomposition available for {node.op.name}")

        replacement_dag = circuit_to_dag(node.op.definition)

        # Substitute controlled operation with its definition
        dag.substitute_node_with_dag(node, replacement_dag)

print("\nTransformed circuit:")
print(dag_to_circuit(dag))
