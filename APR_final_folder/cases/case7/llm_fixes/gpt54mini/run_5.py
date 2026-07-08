from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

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
        # The base gate acts on the non-control qubits
        target_qargs = node.qargs[node.op.num_ctrl_qubits:]

        replacement = DAGCircuit()
        for qreg in dag.qregs.values():
            replacement.add_qreg(qreg)

        replacement.apply_operation_back(
            node.op.base_gate,
            qargs=target_qargs,
            cargs=[],
            params=node.op.params
        )

        print(dag_to_circuit(replacement))
        dag.substitute_node_with_dag(node, replacement)

print(dag_to_circuit(dag))
