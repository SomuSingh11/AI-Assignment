def thermostat_system(T, T_desired, Threshold=2):
    """
    Rule-Based Thermostat System
    Inputs:
        T          - Current Temperature
        T_desired  - Desired Temperature
        Threshold  - Buffer range to prevent rapid switching (default = 2°C)
    Output:
        Heater/Fan ON or OFF based on IF-THEN rules
    """

    print("\n===============================")
    print(f"Current Temperature : {T}°C")
    print(f"Desired Temperature : {T_desired}°C")
    print(f"Threshold           : ±{Threshold}°C")
    print("-------------------------------")

    # IF–THEN Rules
    if T < (T_desired - Threshold):
        print("Rule Triggered: IF T < (T_desired - Threshold)")
        print("Action: Heater = ON 🔥, Fan = OFF ❌")

    elif T > (T_desired + Threshold):
        print("Rule Triggered: IF T > (T_desired + Threshold)")
        print("Action: Heater = OFF ❌, Fan = ON 🌬️")

    else:
        print("Rule Triggered: IF (T_desired - Threshold) ≤ T ≤ (T_desired + Threshold)")
        print("Action: Heater = OFF ❌, Fan = OFF ❌ (Temperature Stable)")


# Example Simulation
if __name__ == "__main__":
    print("=== Rule-Based Thermostat System ===")

    # Desired temperature and sample readings
    T_desired = 24  # Ideal room temperature
    test_temperatures = [18, 22, 24, 26, 29]

    for T in test_temperatures:
        thermostat_system(T, T_desired)
