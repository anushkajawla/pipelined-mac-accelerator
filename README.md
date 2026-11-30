# Pipelined MAC Accelerator — RTL-to-GDSII and PPA Analysis

A digital VLSI design project comparing a baseline Multiply-Accumulate (MAC) unit with a pipelined implementation using Verilog RTL and an open-source RTL-to-GDSII physical design flow.

The project explores how pipelining affects timing, area, and estimated power, from RTL simulation and synthesis through physical implementation and final GDSII generation.


## Implementation Highlights

| Achievement | Result |
|---|---|
| Physical design flow | RTL to GDSII completed |
| Target frequency | 200 MHz |
| Estimated power reduction | 42.9% |
| Critical-path delay reduction | 1.6% |
| Reported area overhead | 8.9% |
| Setup and hold violations | Zero for both designs |
| Visual documentation | 13 screenshots and architecture diagram |

## Project Overview

A Multiply-Accumulate (MAC) unit performs multiplication and addition:

\[
ACC_{next} = ACC_{current} + (A times B)
\]

MAC units are widely used in digital signal processing, image processing, machine learning, and other computationally intensive applications.

This project implements and compares two architectures:

- **Baseline MAC:** Multiplies the input operands and adds the product to the accumulator without an intermediate product pipeline register.
- **Pipelined MAC:** Introduces a product register between multiplication and accumulation to separate the computation across clock cycles.

The objective is to study the trade-offs introduced by pipelining and evaluate both implementations using simulation, synthesis, static timing analysis, and physical design reports.

## Design Specifications

| Parameter | Specification |
|---|---|
| Hardware description language | Verilog |
| Input operands | Signed 16-bit values |
| Product width | 32 bits |
| Accumulator width | 40 bits |
| Clock target | 5.00 ns |
| Standard-cell library | Nangate45 |
| Simulation | Icarus Verilog |
| Waveform analysis | GTKWave |
| Synthesis | Yosys |
| Physical design | OpenROAD-flow-scripts |
| Final layout format | GDSII |

## Architecture

![MAC Architecture Comparison](docs/images/mac_architecture.svg)

*Comparison of the baseline and two-stage pipelined MAC datapaths.*


### 1. Baseline MAC

The baseline implementation performs multiplication and accumulation in the same computation path.

**Data path:**

`Inputs → Multiplier → Accumulation Logic → Accumulator Register`

The multiplication and accumulation logic contribute to the combinational path leading to the accumulator register.

### 2. Pipelined MAC

The pipelined implementation introduces an intermediate register to store the multiplication result.

**Data path:**

`Inputs → Multiplier → Product Register → Accumulation Logic → Accumulator Register`

The added pipeline stage separates multiplication from accumulation. This can reduce the delay of an individual register-to-register path, at the cost of additional registers, area, and pipeline latency.

The pipelined implementation must be evaluated with its different cycle-level behavior in mind; the two architectures should not be assumed to produce results at identical clock cycles.

## Verification

Both designs have dedicated Verilog testbenches and were simulated using Icarus Verilog.

Verification scenarios include:

- Reset behavior and accumulator initialization
- Signed multiplication and accumulation
- Consecutive accumulation operations
- Enable control and state retention
- Pipeline latency and back-to-back operations for the pipelined design
- Signed 40-bit accumulator overflow and wraparound
- Pipeline draining and reset flushing of pending operations

The simulations completed successfully, with the testbenches reporting passing test cases.

### Viewing Waveforms

The generated VCD files can be inspected using GTKWave.

```bash
cd ~/mac_accelerator

gtkwave sim/mac_baseline.vcd
```

To inspect the pipelined design:

```bash
gtkwave sim/mac_pipelined.vcd
```

Useful signals include the clock, reset, enable, input operands, product, accumulator, and internal pipeline registers.


### Functional Simulation Results

#### Baseline MAC

![Baseline Functional Simulation](docs/images/waveforms/01_baseline_functional.png)

Demonstrates signed multiplication, accumulation, synchronous
reset and accumulator retention when enable is deasserted.

#### Baseline Signed Overflow

![Baseline Overflow](docs/images/waveforms/02_baseline_overflow.png)

Demonstrates two's-complement wraparound of the 40-bit accumulator.

#### Pipelined MAC

![Pipelined Functional Simulation](docs/images/waveforms/03_pipelined_functional.png)

Demonstrates registered multiplication, valid-controlled
accumulation and signed arithmetic.

#### Pipeline Latency and Valid Control

![Pipeline Latency](docs/images/waveforms/04_pipeline_latency.png)

The multiplication result is captured in the product register
before accumulation on the following clock edge.
The valid register permits pending operations to complete
even after the input enable is deasserted.

#### Pipelined Signed Overflow

![Pipelined Overflow](docs/images/waveforms/05_pipelined_overflow.png)

Demonstrates signed accumulator wraparound in the pipelined design.

The RTL simulation uses a 10 ns clock period, independently
of the 5 ns physical implementation constraint.

## RTL-to-GDSII Flow

The project follows an open-source digital implementation flow:

1. **RTL design:** Implement the baseline and pipelined MAC architectures in Verilog.
2. **Functional verification:** Simulate the RTL using Icarus Verilog and inspect waveforms using GTKWave.
3. **Logic synthesis:** Use Yosys to synthesize the designs into gate-level netlists.
4. **Floorplanning and placement:** Prepare the physical design and place standard cells.
5. **Clock-tree synthesis:** Build the clock distribution network.
6. **Routing:** Implement signal interconnections.
7. **Timing and physical analysis:** Inspect timing, area, and power reports.
8. **GDSII generation:** Generate final layout files for both implementations.

The physical implementation uses the Nangate45 standard-cell platform with a 5.00 ns target clock period.


## Physical Design Visualization

Both architectures were implemented using OpenROAD
and the Nangate45 standard-cell platform.

The following images were captured from the original
implementation checkpoints and final GDSII files.

### 1. Floorplanning

| Baseline MAC | Pipelined MAC |
|---|---|
| ![Baseline Floorplan](docs/images/baseline/floorplan.png) | ![Pipelined Floorplan](docs/images/pipelined/floorplan.png) |

### 2. Detailed Placement

| Baseline MAC | Pipelined MAC |
|---|---|
| ![Baseline Placement](docs/images/baseline/detailed_placement.png) | ![Pipelined Placement](docs/images/pipelined/detailed_placement.png) |

### 3. Final Physical Layout

| Baseline MAC | Pipelined MAC |
|---|---|
| ![Baseline Final Layout](docs/images/baseline/final_layout.png) | ![Pipelined Final Layout](docs/images/pipelined/final_layout.png) |

### 4. Detailed Routing View

| Baseline MAC | Pipelined MAC |
|---|---|
| ![Baseline Routing](docs/images/baseline/routing_detail.png) | ![Pipelined Routing](docs/images/pipelined/routing_detail.png) |

The final layouts and routing close-ups were rendered
using KLayout. Floorplan and detailed placement images
were generated directly from OpenROAD databases.

## Repository Structure

```text
pipelined-mac-accelerator/
├── docs/
│   ├── images/
│   │   ├── mac_architecture.svg
│   │   ├── baseline/
│   │   ├── pipelined/
│   │   └── waveforms/
│   ├── design_spec.md
│   ├── synthesis_results.md
│   └── verification.md
├── physical_design/
├── results/
│   ├── PPA_COMPARISON.md
│   ├── gds/
│   │   ├── mac_baseline_final.gds
│   │   └── mac_pipelined_final.gds
│   ├── reports/
│   └── synthesis/
├── rtl/
│   ├── mac_baseline.v
│   └── mac_pipelined.v
├── scripts/
│   ├── capture_mac_layout.py
│   ├── capture_mac_placement.tcl
│   ├── synth_mac.ys
│   └── synth_mac_pipelined.ys
├── sim/
│   ├── mac_baseline.vcd
│   └── mac_pipelined.vcd
├── synthesis/
│   ├── mac_baseline_netlist.v
│   └── mac_pipelined_netlist.v
├── tb/
│   ├── tb_mac_baseline.v
│   └── tb_mac_pipelined.v
├── .gitignore
└── README.md
```

## PPA Comparison

The following values are taken from the collected physical-design reports.

| Metric | Baseline MAC | Pipelined MAC |
|---|---:|---:|
| Reported design area (µm²) | 2700.432 | 2940.630 |
| Critical-path delay (ns) | 2.4442 | 2.4053 |
| Reported slack (ns) | +2.5983 | +2.6484 |
| Estimated power (mW) | 5.83 | 3.33 |
| Setup violations | 0 | 0 |
| Hold violations | 0 | 0 |
| Final GDSII generated | Yes | Yes |

### Results and Observations

- **Area:** The pipelined implementation has approximately 8.9% higher reported area, reflecting the cost of the additional pipeline register and associated logic.
- **Critical-path delay:** The reported delay decreases from 2.4442 ns to 2.4053 ns, an improvement of approximately 1.6%.
- **Timing slack:** Both implementations report positive slack under the configured timing constraints.
- **Estimated power:** The collected reports show a reduction from 5.83 mW to 3.33 mW. These are tool estimates, not measured silicon power; the comparison depends on the flow's activity and power-estimation assumptions.
- **Physical implementation:** Final GDSII files were generated for both designs, and the collected reports show zero setup and hold violations.

The results demonstrate that pipelining involves trade-offs rather than automatically improving every PPA metric. In this implementation, the reported timing improvement is modest and comes with increased area.

## Key Learnings

- Designing and verifying parameterized-width arithmetic datapaths in Verilog
- Understanding signed multiplication, accumulation, reset, and enable behavior
- Comparing combinational and pipelined architectures
- Running RTL simulation and interpreting VCD waveforms
- Synthesizing RTL into standard-cell netlists
- Reading static timing analysis reports and understanding critical paths and slack
- Evaluating area and estimated power trade-offs
- Following an open-source RTL-to-GDSII implementation flow
- Managing design artifacts and version control using Git and GitHub

## Tools Used

- Verilog
- Icarus Verilog
- GTKWave
- Yosys
- OpenROAD-flow-scripts
- Nangate45 standard-cell library
- KLayout
- Docker
- Linux / Ubuntu
- Git and GitHub

## Limitations and Future Improvements

Potential extensions include:

- Improving the pipelined architecture and investigating the critical path in greater detail
- Comparing multiple pipeline configurations
- Running controlled power estimation with documented switching activity
- Adding automated regression tests and reproducible result-generation scripts
- Adding dedicated clock-tree synthesis visualization and analysis
- Investigating setup and hold timing across different clock constraints

## Disclaimer

This is an educational VLSI design and physical implementation project. Reported results are specific to the RTL, constraints, standard-cell library, and open-source tool flow used. Generated GDSII layouts and tool reports do not imply fabrication, silicon validation, or sign-off for a production chip.

## Author

**Anushka**

ECE Graduate, 2026

[GitHub Repository](https://github.com/anushkajawla/pipelined-mac-accelerator)
