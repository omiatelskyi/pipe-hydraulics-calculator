"""Pipe hydraulics: Darcy-Weisbach with Haaland friction factor."""
from dataclasses import dataclass
import math
G = 9.80665

@dataclass
class PipeInput:
    flow_m3h: float; pipe_id_mm: float; length_m: float; roughness_mm: float
    fluid_density_kg_m3: float; viscosity_cp: float; static_lift_m: float = 0.0
    minor_loss_k: float = 0.0; pump_efficiency: float = 0.75

@dataclass
class PipeResult:
    velocity_ms: float; reynolds: float; friction_factor: float
    friction_head_m: float; minor_head_m: float; total_head_m: float
    pressure_drop_kpa: float; pump_power_kw: float; regime: str

def analyse(inp: PipeInput) -> PipeResult:
    d = inp.pipe_id_mm / 1000.0
    q = inp.flow_m3h / 3600.0
    area = math.pi * d**2 / 4.0
    v = q / area
    nu = (inp.viscosity_cp / 1000.0) / inp.fluid_density_kg_m3  # m2/s
    re = v * d / nu
    if re < 2300:
        f = 64.0 / re if re > 0 else 0.0; regime = "laminar"
    else:
        rel = (inp.roughness_mm / 1000.0) / d
        f = (-1.8 * math.log10((rel/3.7)**1.11 + 6.9/re)) ** -2
        regime = "turbulent" if re >= 4000 else "transitional"
    hf = f * (inp.length_m / d) * v**2 / (2*G)
    hm = inp.minor_loss_k * v**2 / (2*G)
    total = hf + hm + inp.static_lift_m
    dp = inp.fluid_density_kg_m3 * G * (hf + hm) / 1000.0
    power = inp.fluid_density_kg_m3 * G * q * total / (inp.pump_efficiency * 1000.0)
    return PipeResult(round(v,4), round(re,1), round(f,5), round(hf,4), round(hm,4),
                      round(total,4), round(dp,3), round(power,3), regime)
