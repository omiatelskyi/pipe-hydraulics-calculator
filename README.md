# Pipe Hydraulics Calculator

Pipe flow hydraulics: Reynolds number, Darcy friction factor
(Haaland equation), Darcy-Weisbach head loss, pressure drop,
flow velocity, and pump hydraulic power for a required duty point.

## Usage
```python
from hydraulics import PipeInput, analyse
r = analyse(PipeInput(
    flow_m3h=54.0, pipe_id_mm=150.0, length_m=220.0,
    roughness_mm=0.045, fluid_density_kg_m3=998.0, viscosity_cp=1.0,
    static_lift_m=18.0,
))
print(r.velocity_ms, r.reynolds, r.friction_factor, r.total_head_m, r.pump_power_kw)
```

## Tests
```bash
python -m unittest discover -v
```

## Author
Oleksii Miatelskyi — Mechanical Engineer, Port Alberni, BC, Canada.
