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

print(circuit)

dag = circuit_to_dag(circuit)

for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        # Build a replacement circuit/DAG for the base gate on the target qubits only.
        # This is only valid if you truly want to drop the control logic.
        unctl_circ = QuantumCircuit(len(node.qargs[node.op.num_ctrl_qubits:]))
        unctl_circ.append(
            node.op.base_gate,
            list(range(len(node.qargs[node.op.num_ctrl_qubits:])))
        )

        unctl_dag = circuit_to_dag(unctl_circ)

        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))
