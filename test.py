from crc import Calculator, Crc16
import serial
import sys
import time 

# Any Device

ADDRESS_CODE              = [0xFF]

# Error Codes

ERROR_FRAME               = [0x80]
ERROR_READ                = [0x83]
ERROR_WRITE               = [0x86]
ERROR_WRITE_MULTIPLE      = [0x90]
ERROR_RESTORE_DEFAULTS    = [0xF8]
ERROR_CLEAR_HISTORY       = [0xF9]

# Function Codes

FUNCTION_READ             = [0x03]
FUNCTION_WRITE            = [0x06]
FUNCTION_WRITE_MULTIPLE   = [0x10]
FUNCTION_RESTORE_DEFAULTS = [0x78]
FUNCTION_CLEAR_HISTORY    = [0x79]

# Starting Address
# Read Only
BACKUP_BATTERY_SOC                       = [0x01, 0x00]
BACKUP_BATTERY_VOLTAGE                   = [0x01, 0x01]
TOTAL_CHARGING_CURRENT                   = [0x01, 0x02]
GENERATOR_VOLTAGE                        = [0x01, 0x04]
GENERATOR_CHARGING_CURRENT               = [0x01, 0x05]
GENERATOR_CHARGING_POWER                 = [0x01, 0x06]
SOLAR_PANEL_VOLTAGE                      = [0x01, 0x07]
SOLAR_PANEL_CURRENT                      = [0x01, 0x08]
SOLAR_CHARGING_POWER                     = [0x01, 0x09]
DAILY_MINIMUM_BACKUP_BATTERY_VOLTAGE     = [0x01, 0x0B]
DAILY_MAXIMUM_BACKUP_BATTERY_VOLTAGE     = [0x01, 0x0C]
DAILY_MAXIMUM_CHARGING_CURRENT           = [0x01, 0x0D]
DAILY_MAXIMUM_CHARGING_POWER             = [0x01, 0x0F]
DAILY_CHARGING_AMP_HOURS                 = [0x01, 0x11]
DAILY_POWER_GENERATION                   = [0x01, 0x13]
TOTAL_OPERATION_DAYS                     = [0x01, 0x15]
TOTAL_BACKUP_BATTERY_OVER_DISCHARGE_TIME = [0x01, 0x16]
TOTAL_BACKUP_BATTERY_FULLY               = [0x01, 0x17]
TOTAL_BACKUP_BATTERY_CHARGING_AMP_HOURS4 = [0x01, 0x18]
CUMULATIVE_POWER_GENERATION4             = [0x01, 0x1C]
LOW_8_BITS_CHARGING_STATUS               = [0x01, 0x20]
HIGH_16_BITS_FAULT                       = [0x01, 0x21]
LOW_16_BITS_FAULT                        = [0x01, 0x22]
ACTUAL_CHARGING_POWER_AT_CHARGER_OUTPUT  = [0x01, 0x24]
CHARGING_STATUS_MONITORING               = [0x01, 0x25]
IGNITION_SIGNAL_LINE_STATUS              = [0x01, 0x26]
# Read/Write
SYSTEM_VOLTAGE_SETTING_AND_DETECTED_VOLT = [0xE0, 0x03]
BACKUP_BATTERY_TYPE                      = [0xE0, 0x04]
OVERVOLTAGE_THRESHOLD                    = [0xE0, 0x05]
CHARGING_LIMIT_VOLTAGE                   = [0xE0, 0x06]
EQUALIZATION_CHARGING_VOLTAGE            = [0xE0, 0x07]
BOOST_CHARGING_VOLTAGE                   = [0xE0, 0x08]
FLOAT_CHARGING_VOLTAGE                   = [0xE0, 0x09]
BOOST_CHARGING_RETURN_VOLTAGE            = [0xE0, 0x0A]
OVER_DISCHARGE_RETURN_VOLTAGE            = [0xE0, 0x0B]
UNDERVOLTAGE_WARNING_VOLTAGE             = [0xE0, 0x0C]
OVER_DISCHARGE_VOLTAGE                   = [0xE0, 0x0D]
DISCHARGE_LIMIT_VOLTAGE                  = [0xE0, 0x0E]
OVER_DISCHARGE_DELAY_TIME                = [0xE0, 0x10]
EQUALIZATION_CHARGING_TIME               = [0xE0, 0x11]
BOOST_CHARGING_TIME                      = [0xE0, 0x12]
EQUALIZATION_CHARGING_INTERVAL           = [0xE0, 0x13]
TEMPERATURE_COMPENSATION_COEFFICIENT     = [0xE0, 0x14]
REVERSE_CHARGING_JUDGMENT_VOLTAGE        = [0xE0, 0x20]
SOLAR_LOW_POWER_CUTOFF_CURRENT           = [0xE0, 0x38]

#
# Exception code description:
# 01H -- Unsupported function code
# 02H -- Incorrect PDU starting address or PDU starting address + data length exceeds legal range
# 03H -- Data for reading registers or writing registers is too long
# 04H -- Client failed to read or write registers
# 05H -- Incorrect checksum in server data
#
calculator = Calculator(Crc16.MODBUS)

try:
	connection = serial.Serial('/dev/ttyUSB0', 9600, timeout=3)
except e:
	print(e)
	raise Exception("Unable to open Serial port")
	exit

connection.flushInput()
connection.flushOutput()

# WRITE
# Request:  device(byte), function(byte=0x06), address(word), data(word), crc(word): length: 8
# Response: device(byte), function(byte), address(word), data(word), crc(word): length: 8
# Exception:device(byte), error(byte=0x86), exception(byte=1-4), crc(word)
command = bytearray(ADDRESS_CODE + FUNCTION_WRITE + SOLAR_LOW_POWER_CUTOFF_CURRENT + [0x00, 0x64])

crc = calculator.checksum(command)

bites = crc.to_bytes(2, byteorder=sys.byteorder, signed=False)

command.append(bites[0])
command.append(bites[1])

print("Set Solar Low Power Cutoff Current:")
connection.write(command)
print(command)
#connection.flushOutput()

time.sleep(1)

#connection.flushInput()
result = connection.read_all()

print(result)


# READ
# Request:  device(byte), function(byte=0x03), address(word), num_words(word), crc(word): length: 8
# Response: device(byte), function(byte), length(byte), data(word,,,), crc(word): length: 7
# Exception:device(byte), error(byte=0x83), exception(byte=1-4), crc(word)
command = bytearray(ADDRESS_CODE + FUNCTION_READ + SOLAR_LOW_POWER_CUTOFF_CURRENT + [0x00, 0x01])

crc = calculator.checksum(command)

bites = crc.to_bytes(2, byteorder=sys.byteorder, signed=False)

command.append(bites[0])
command.append(bites[1])

print("Get Solar Low Power Cutoff Current:")
connection.write(command)
print(command)
#connection.flushOutput()

time.sleep(1)

#connection.flushInput()
result = connection.read_all()

print(result)


print("Get Solar Panel Voltage:")
command = bytearray(ADDRESS_CODE + FUNCTION_READ + SOLAR_PANEL_VOLTAGE + [0x00, 0x01])

crc = calculator.checksum(command)

bites = crc.to_bytes(2, byteorder=sys.byteorder, signed=False)

command.append(bites[0])
command.append(bites[1])

connection.write(command)
print(command)
#connection.flushOutput()

time.sleep(1)

#connection.flushInput()
result = connection.read_all()

print(result)

exit

