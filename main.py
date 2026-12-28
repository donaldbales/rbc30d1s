import rbc30d1s

controller = rbc30d1s.Rbc30d1s('/dev/ttyUSB0', 9600)

controller.read(controller.SOLAR_PANEL_VOLTAGE)

exit(0)
