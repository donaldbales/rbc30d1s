import rbc30d1s

controller = rbc30d1s.Rbc30d1s('/dev/ttyUSB0', 9600)

controller.read(controller.BACKUP_BATTERY_SOC)
controller.read(controller.BACKUP_BATTERY_VOLTAGE)
controller.read(controller.IGNITION_SIGNAL_LINE_STATUS)
#controller.read_historical_data(0)
#controller.read_historical_data_with_timestamp(0)
print(controller.read_dynamic_data())

exit(0)
