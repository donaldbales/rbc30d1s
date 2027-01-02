import rbc30d1s

controller = rbc30d1s.Rbc30d1s('/dev/ttyUSB0', 9600)

controller.write(controller.SOLAR_LOW_POWER_CUTOFF_CURRENT, [0x00, 0x64])

cd = controller.read_configuration_data()

# Default values
# overvoltage_threshold:                       160
# charging_limit_voltage:                      150
# equalization_charging_voltage:               148
# boost_charging_voltage:                      146
# float_charging_voltage:                      138
# boost_charging_return_voltage:               132
# over_discharge_return_voltage:               126
# undervoltage_warning_voltage:                120
# over_discharge_voltage:                      111
# discharge_limit_voltage:                     106
# ...

# You need to set the battery type to Custom in order to chage other voltage settings
controller.write(controller.BACKUP_BATTERY_TYPE, [0x00, 0x00])

controller.write_continuous(controller.OVERVOLTAGE_THRESHOLD, [0x00, 0xA1, 0x00, 0x97])

cd = controller.read_configuration_data()

controller.write_continuous(controller.OVERVOLTAGE_THRESHOLD, [0x00, 0xA0, 0x00, 0x96])

controller.write(controller.BACKUP_BATTERY_TYPE, [0x00, 0x02])

cd = controller.read_configuration_data()

# exit(0)

system_voltage_setting_and_detected_voltage = controller.read(controller.SYSTEM_VOLTAGE_SETTING_AND_DETECTED_VOLTAGE)
backup_battery_type                         = controller.read(controller.BACKUP_BATTERY_TYPE)                        
overvoltage_threshold                       = controller.read(controller.OVERVOLTAGE_THRESHOLD)                      
charging_limit_voltage                      = controller.read(controller.CHARGING_LIMIT_VOLTAGE)                     
equalization_charging_voltage               = controller.read(controller.EQUALIZATION_CHARGING_VOLTAGE)              
boost_charging_voltage                      = controller.read(controller.BOOST_CHARGING_VOLTAGE)                     
float_charging_voltage                      = controller.read(controller.FLOAT_CHARGING_VOLTAGE)                     
boost_charging_return_voltage               = controller.read(controller.BOOST_CHARGING_RETURN_VOLTAGE)              
over_discharge_return_voltage               = controller.read(controller.OVER_DISCHARGE_RETURN_VOLTAGE)              
undervoltage_warning_voltage                = controller.read(controller.UNDERVOLTAGE_WARNING_VOLTAGE)               
over_discharge_voltage                      = controller.read(controller.OVER_DISCHARGE_VOLTAGE)                     
discharge_limit_voltage                     = controller.read(controller.DISCHARGE_LIMIT_VOLTAGE)                    
over_discharge_delay_time                   = controller.read(controller.OVER_DISCHARGE_DELAY_TIME)                  
equalization_charging_time                  = controller.read(controller.EQUALIZATION_CHARGING_TIME)                 
boost_charging_time                         = controller.read(controller.BOOST_CHARGING_TIME)                        
equalization_charging_interval              = controller.read(controller.EQUALIZATION_CHARGING_INTERVAL)             
temperature_compensation_coefficient        = controller.read(controller.TEMPERATURE_COMPENSATION_COEFFICIENT)       
reverse_charging_judgment_voltage           = controller.read(controller.REVERSE_CHARGING_JUDGMENT_VOLTAGE)          
solar_low_power_cutoff_current              = controller.read(controller.SOLAR_LOW_POWER_CUTOFF_CURRENT)             

cd = controller.read_configuration_data()

if system_voltage_setting_and_detected_voltage != cd.system_voltage_setting_and_detected_voltage:
    print("system_voltage_setting_and_detected_voltage is not equal!")
if backup_battery_type != cd.backup_battery_type:
    print("backup_battery_type is not equal!")
if overvoltage_threshold != cd.overvoltage_threshold:
    print("overvoltage_threshold is not equal!")
if charging_limit_voltage != cd.charging_limit_voltage:
    print("charging_limit_voltage is not equal!")
if equalization_charging_voltage != cd.equalization_charging_voltage:
    print("equalization_charging_voltage is not equal!")
if boost_charging_voltage != cd.boost_charging_voltage:
    print("boost_charging_voltage is not equal!")
if float_charging_voltage != cd.float_charging_voltage:
    print("float_charging_voltage is not equal!")
if boost_charging_return_voltage != cd.boost_charging_return_voltage:
    print("boost_charging_return_voltage is not equal!")
if over_discharge_return_voltage != cd.over_discharge_return_voltage:
    print("over_discharge_return_voltage is not equal!")
if undervoltage_warning_voltage != cd.undervoltage_warning_voltage:
    print("undervoltage_warning_voltage is not equal!")
if over_discharge_voltage != cd.over_discharge_voltage:
    print("over_discharge_voltage is not equal!")
if discharge_limit_voltage != cd.discharge_limit_voltage:
    print("discharge_limit_voltage is not equal!")
if over_discharge_delay_time != cd.over_discharge_delay_time:
    print("over_discharge_delay_time is not equal!")
if equalization_charging_time != cd.equalization_charging_time:
    print("equalization_charging_time is not equal!")
if boost_charging_time != cd.boost_charging_time:
    print("boost_charging_time is not equal!")
if equalization_charging_interval != cd.equalization_charging_interval:
    print("equalization_charging_interval is not equal!")
if temperature_compensation_coefficient != cd.temperature_compensation_coefficient:
    print("temperature_compensation_coefficient is not equal!")
if reverse_charging_judgment_voltage != cd.reverse_charging_judgment_voltage:
    print("reverse_charging_judgment_voltage is not equal!")
if solar_low_power_cutoff_current != cd.solar_low_power_cutoff_current:
    print("solar_low_power_cutoff_current is not equal!")

print("\n")

backup_battery_soc                        = controller.read(controller.BACKUP_BATTERY_SOC)
backup_battery_voltage                    = controller.read(controller.BACKUP_BATTERY_VOLTAGE)
total_charging_current                    = controller.read(controller.TOTAL_CHARGING_CURRENT)
generator_voltage                         = controller.read(controller.GENERATOR_VOLTAGE)
generator_charging_current                = controller.read(controller.GENERATOR_CHARGING_CURRENT)
generator_charging_power                  = controller.read(controller.GENERATOR_CHARGING_POWER)
solar_panel_voltage                       = controller.read(controller.SOLAR_PANEL_VOLTAGE)
solar_panel_current                       = controller.read(controller.SOLAR_PANEL_CURRENT)
solar_charging_power                      = controller.read(controller.SOLAR_CHARGING_POWER)
daily_minimum_backup_battery_voltage      = controller.read(controller.DAILY_MINIMUM_BACKUP_BATTERY_VOLTAGE)
daily_maximum_backup_battery_voltage      = controller.read(controller.DAILY_MAXIMUM_BACKUP_BATTERY_VOLTAGE)
daily_maximum_charging_current            = controller.read(controller.DAILY_MAXIMUM_CHARGING_CURRENT)
daily_maximum_charging_power              = controller.read(controller.DAILY_MAXIMUM_CHARGING_POWER)
daily_charging_amp_hours                  = controller.read(controller.DAILY_CHARGING_AMP_HOURS)
daily_power_generation                    = controller.read(controller.DAILY_POWER_GENERATION)
total_operation_days                      = controller.read(controller.TOTAL_OPERATION_DAYS)
total_backup_battery_over_discharge_times = controller.read(controller.TOTAL_BACKUP_BATTERY_OVER_DISCHARGE_TIMES)
total_backup_battery_fully                = controller.read(controller.TOTAL_BACKUP_BATTERY_FULLY)
total_backup_battery_charging_amp_hours   = controller.read(controller.TOTAL_BACKUP_BATTERY_CHARGING_AMP_HOURS)
cumulative_power_generation               = controller.read(controller.CUMULATIVE_POWER_GENERATION)
low_8_bits_charging_status                = controller.read(controller.LOW_8_BITS_CHARGING_STATUS)
high_16_bits_fault                        = controller.read(controller.HIGH_16_BITS_FAULT)
low_16_bits_fault                         = controller.read(controller.LOW_16_BITS_FAULT)
actual_charging_power_at_charger_output   = controller.read(controller.ACTUAL_CHARGING_POWER_AT_CHARGER_OUTPUT)
charging_status_monitoring                = controller.read(controller.CHARGING_STATUS_MONITORING)
ignition_signal_line_status               = controller.read(controller.IGNITION_SIGNAL_LINE_STATUS)

dd = controller.read_dynamic_data()

if backup_battery_soc != dd.backup_battery_soc:
    print("backup_battery_soc is not equal!")
if backup_battery_voltage != dd.backup_battery_voltage:
    print("backup_battery_voltage is not equal!")
if total_charging_current != dd.total_charging_current:
    print("total_charging_current is not equal!")
if generator_voltage != dd.generator_voltage:
    print("generator_voltage is not equal!")
if generator_charging_current != dd.generator_charging_current:
    print("generator_charging_current is not equal!")
if generator_charging_power != dd.generator_charging_power:
    print("generator_charging_power is not equal!")
if solar_panel_voltage != dd.solar_panel_voltage:
    print("solar_panel_voltage is not equal!")
if solar_panel_current != dd.solar_panel_current:
    print("solar_panel_current is not equal!")
if solar_charging_power != dd.solar_charging_power:
    print("solar_charging_power is not equal!")
if daily_minimum_backup_battery_voltage != dd.daily_minimum_backup_battery_voltage:
    print("daily_minimum_backup_battery_voltage is not equal!")
if daily_maximum_backup_battery_voltage != dd.daily_maximum_backup_battery_voltage:
    print("daily_maximum_backup_battery_voltage is not equal!")
if daily_maximum_charging_current != dd.daily_maximum_charging_current:
    print("daily_maximum_charging_current is not equal!")
if daily_maximum_charging_power != dd.daily_maximum_charging_power:
    print("daily_maximum_charging_power is not equal!")
if daily_charging_amp_hours != dd.daily_charging_amp_hours:
    print("daily_charging_amp_hours is not equal!")
if daily_power_generation != dd.daily_power_generation:
    print("daily_power_generation is not equal!")
if total_operation_days != dd.total_operation_days:
    print("total_operation_days is not equal!")
if total_backup_battery_over_discharge_times != dd.total_backup_battery_over_discharge_times:
    print("total_backup_battery_over_discharge_times is not equal!")
if total_backup_battery_fully != dd.total_backup_battery_fully:
    print("total_backup_battery_fully is not equal!")
if total_backup_battery_charging_amp_hours != dd.total_backup_battery_charging_amp_hours:
    print("total_backup_battery_charging_amp_hours is not equal!")
if cumulative_power_generation != dd.cumulative_power_generation:
    print("cumulative_power_generation is not equal!")
if low_8_bits_charging_status != dd.low_8_bits_charging_status:
    print("low_8_bits_charging_status is not equal!")
if high_16_bits_fault != dd.high_16_bits_fault:
    print("high_16_bits_fault is not equal!")
if low_16_bits_fault != dd.low_16_bits_fault:
    print("low_16_bits_fault is not equal!")
if actual_charging_power_at_charger_output != dd.actual_charging_power_at_charger_output:
    print("actual_charging_power_at_charger_output is not equal!")
if charging_status_monitoring != dd.charging_status_monitoring:
    print("charging_status_monitoring is not equal!")
if ignition_signal_line_status != dd.ignition_signal_line_status:
    print("ignition_signal_line_status is not equal!")

hd = controller.read_historical_data(0)

ts = controller.read_historical_data_with_timestamp(0)

exit(0)
