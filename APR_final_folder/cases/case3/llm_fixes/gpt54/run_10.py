measurement_basis=PauliMeasurementBasis(),
preparation_basis=PauliMeasurementBasis(),


circ = QuantumCircuit(1,1)
circ.x(0)


from qiskit import QuantumCircuit
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2

# Backend
backend = AerSimulator.from_backend(FakeParisV2())

# Target process: X gate on 1 qubit
circ = QuantumCircuit(1)
circ.x(0)

# Process tomography
# Use a preparation basis for preparation, and a measurement basis for measurement.
tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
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


    from qiskit_experiments.library.tomography.basis import (
        PauliMeasurementBasis,
        PauliPreparationBasis,
    )
    

    from qiskit_ibm_runtime.fake_provider import FakeParisV2