"""教学基线的代数设计校核；不执行PLECS仿真。单位均为SI。"""
import argparse
import json
import math
from pathlib import Path
import numpy as np


def calculate():
    s_nom, u_ll, f_nom, v_dc = 1000.0, 120.0, 50.0, 250.0
    f_sw, inductance, resistance, capacitance = 20000.0, 0.003, 0.2, 5e-6
    f_i, f_v, f_power = 500.0, 50.0, 5.0
    w_nom, w_i, w_v = 2*math.pi*f_nom, 2*math.pi*f_i, 2*math.pi*f_v
    u_phase = u_ll/math.sqrt(3)
    e_peak = math.sqrt(2)*u_phase
    i_rms = s_nom/(math.sqrt(3)*u_ll)
    i_peak = math.sqrt(2)*i_rms
    ripple = v_dc/(4*f_sw*inductance)
    k_pi, k_ii = inductance*w_i, resistance*w_i
    k_pv, k_iv = capacitance*w_v, capacitance*w_v**3/w_i
    reduced_roots = np.roots([1, w_i, w_i*k_pv/capacitance, w_i*k_iv/capacitance])
    return {
        'status': '文献方法下的自算教学示例；未建模，未仿真，未确认实验室参数',
        'method_source': 'UNIFI Reference Design Tutorial (2025), §2.2与§3；DOI 10.2172/2583465',
        'inputs': {'S_VA': s_nom, 'U_LL_RMS_V': u_ll, 'f_Hz': f_nom, 'Vdc_V': v_dc,
                   'fsw_Hz': f_sw, 'L_H_per_phase': inductance, 'R_ohm_per_phase': resistance,
                   'C_F_per_phase': capacitance, 'current_crossover_Hz': f_i,
                   'voltage_design_crossover_Hz': f_v, 'power_LPF_Hz': f_power},
        'rated_quantities': {'U_phase_RMS_V': u_phase, 'E_phase_peak_V': e_peak,
                             'I_RMS_A': i_rms, 'I_peak_A': i_peak,
                             'Zbase_ohm': u_ll**2/s_nom},
        'filter_checks': {'f_LC_Hz': 1/(2*math.pi*math.sqrt(inductance*capacitance)),
                          'capacitor_Q_abs_var': w_nom*capacitance*u_ll**2,
                          'capacitor_Q_fraction': w_nom*capacitance*u_ll**2/s_nom,
                          'C_max_for_5pct_Q_F': 0.05*s_nom/(w_nom*u_ll**2),
                          'delta_I_peak_to_peak_estimate_A': ripple,
                          'ripple_to_rated_peak_fraction': ripple/i_peak,
                          'L_min_for_20pct_rated_peak_ripple_H': v_dc/(4*f_sw*0.2*i_peak),
                          'SPWM_nominal_modulation': 2*e_peak/v_dc},
        'PI_SI': {'Kpi_V_per_A': k_pi, 'Kii_V_per_A_s': k_ii,
                  'Kpv_A_per_V': k_pv, 'Kiv_A_per_V_s': k_iv},
        'droop_SI': {'mf_Hz_per_W': 0.5/s_nom, 'mw_rad_per_s_per_W': 2*math.pi*0.5/s_nom,
                     'nE_Vpeak_per_var': 0.05*e_peak/s_nom, 'P0_W': 0, 'Q0_var': 0},
        'power_LPF_tau_s': 1/(2*math.pi*f_power),
        'nominal_loads': {'R_for_500W_ohm_per_phase': u_ll**2/500,
                          'R_for_1000W_ohm_per_phase': u_ll**2/1000,
                          'RL_for_800W_300var_R_ohm': u_ll**2*800/(800**2+300**2),
                          'RL_for_800W_300var_L_H': u_ll**2*300/((800**2+300**2)*w_nom)},
        'reduced_model_check': {
            'assumptions': '连续解耦单轴；电流环wi/(s+wi)；无采样延时、饱和、网侧动态',
            'voltage_loop_phase_margin_deg': 90-2*math.degrees(math.atan(w_v/w_i)),
            'roots_real_imag_per_s': [[float(z.real), float(z.imag)] for z in reduced_roots],
            'is_hurwitz_for_reduced_model': bool(all(z.real < 0 for z in reduced_roots)),
            'excluded_claim': '不能证明完整LC/PWM/离散/下垂系统稳定，也不能验证开关纹波'},
        'delay_example': {'assumed_delay_s': 75e-6,
                          'phase_lag_at_current_crossover_deg': 360*f_i*75e-6,
                          'note': '仅示例估计，实际采样/PWM更新/滤波延时需依据实现测定'},
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = json.dumps(calculate(), ensure_ascii=False, indent=2)
    if args.output:
        with args.output.open('x', encoding='utf-8') as handle:
            handle.write(result + '\n')
    else:
        print(result)
