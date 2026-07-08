unctl_dag.apply_operation_back(node.op.base_gate,
                               node.qargs[node.op.num_ctrl_qubits:],
                               node.op.params)


from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

qr = QuantumRegister(4, 'qr')

# Build GHZ gate and its controlled version
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)

ghz_gate = ghz_circuit.to_gate()
cghz_gate = ghz_gate.control(1)

# Circuit with the controlled GHZ gate
circuit = QuantumCircuit(qr)
circuit.append(cghz_gate, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

dag = circuit_to_dag(circuit)

for node in list(dag.topological_op_nodes()):
    if isinstance(node.op, ControlledGate):
        # Use the controlled gate's definition if available
        replacement = DAGCircuit()
        for qreg in dag.qregs.values():
            replacement.add_qreg(qreg)

        # Map the controlled gate's definition onto the same qubits
        # If definition is unavailable, fall back to the base gate decomposition is not valid here.
        if node.op.definition is None:
            raise ValueError("Controlled gate has no definition available for substitution.")

        # Build a circuit from the controlled gate definition and convert it to DAG
        def_circuit = QuantumCircuit(*node.op.definition.qregs, name=node.op.name)
        def_circuit.data = node.op.definition.data
        def_dag = circuit_to_dag(def_circuit)

        # Substitute using the gate's full definition
        dag.substitute_node_with_dag(node, def_dag)

print("Decomposed circuit:")
print(dag_to_circuit(dag))