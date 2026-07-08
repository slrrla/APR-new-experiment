preparation_basis=PauliMeasurementBasis()


from qiskit import QuantumCircuit
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2 as FakeParis

# Backend
backend = AerSimulator.from_backend(FakeParis())

# Circuit under test
circ = QuantumCircuit(1, 1)
circ.x(0)

# Use the correct basis types:
# - preparation_basis: state preparation basis
# - measurement_basis: measurement basis
tomo = ProcessTomography(
    circuit=circ,
    preparation_basis=PauliPreparationBasis(),
    measurement_basis=PauliMeasurementBasis(),
    preparation_indices=None,
    measurement_indices=None,
    basis_indices=None,
    physical_qubits=None,
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run without analysis
expdata_no_analysis = tomo.run(backend=backend, analysis=False).block_for_results()
print("Run without analysis completed.")

# Run with analysis
expdata_with_analysis = tomo.run(backend=backend, analysis=True).block_for_results()
print("Run with analysis completed.")

# Optional: inspect analysis results
for result in expdata_with_analysis.analysis_results():
    print(result)


from qiskit import QuantumCircuit
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2 as FakeParis

backend = AerSimulator.from_backend(FakeParis())

circ = QuantumCircuit(1, 1)
circ.x(0)

tomo = ProcessTomography(
    circuit=circ,
    preparation_basis=PauliPreparationBasis(),
    measurement_basis=PauliMeasurementBasis(),
    preparation_qubits=None,
    measurement_qubits=None,
    basis_indices=None,
    qubits=None,
)

print(f"There are {len(tomo.circuits())} circuits to run")

expdata = tomo.run(backend=backend, analysis=True).block_for_results()
print("Run with analysis completed.")

for result in expdata.analysis_results():
    print(result)


    from qiskit_ibm_runtime.fake_provider import FakeParisV2
    

    from qiskit.test.mock import FakeParis