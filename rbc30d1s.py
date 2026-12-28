# -*- coding: utf-8 -*-
#
# rbc30d1s.py - Renogy RBC30D1S 30AA DC-DC Battery Charger with MPPT
# Copyright (C) 2026  Donald J. Bales, donaldbales.com
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation; either version 2
# of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301, USA.

from crc import Calculator, Crc16
import serial
import sys
import time

class Rbc30d1s:
    """

    """

    # Any Device

    DEVICE                    = [0xFF]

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

    def __init__(self, port, baud_rate):
        try:
            self.connection = serial.Serial(port, baud_rate, timeout=5)
        except e:
            print(e)
            raise Exception("Unable to open Serial port")
            exit(1)

        self.connection.flushInput()
        self.connection.flushOutput()
        self.calculator = Calculator(Crc16.MODBUS)

    def checksum(self, command):
        crc = self.calculator.checksum(command)
        bites = crc.to_bytes(2, byteorder=sys.byteorder, signed=False)
        result = command
        result.append(bites[0])
        result.append(bites[1])
        return result

    # READ
    # Request:  device(byte), function(byte=0x03), address(word), num_words(word), crc(word): length: 8
    # Response: device(byte), function(byte), length(byte), data(word,,,), crc(word): length: 7
    # Exception:device(byte), error(byte=0x83), exception(byte=1-4), crc(word)
    def read(self, starting_address):
        if not isinstance(starting_address, list):
            raise
        if len(starting_address) != 2:
            raise
        command = bytearray(self.DEVICE + self.FUNCTION_READ + starting_address + [0x00, 0x01])
        self.connection.write(self.checksum(command))
        print(command)
        time.sleep(1)
        response = self.connection.read_all()
        print("          " + repr(bytes(response)))
        result = int.from_bytes(bytes([response[3], response[4]]))
        print(result)
        return result

    # WRITE
    # Request:  device(byte), function(byte=0x06), address(word), data(word), crc(word): length: 8
    # Response: device(byte), function(byte), address(word), data(word), crc(word): length: 8
    # Exception:device(byte), error(byte=0x86), exception(byte=1-4), crc(word)
    def write(self, starting_address, datum):
        if not isinstance(starting_address, list):
            raise
        if len(starting_address) != 2:
            raise
        if not isinstance(datum, list):
            raise
        if len(datum) != 2:
            raise
        command = bytearray(self.DEVICE + self.FUNCTION_WRITE + starting_address + datum)
        self.connection.write(self.checksum(command))
        print(command)
        time.sleep(1)
        result = self.connection.read_all()
        print(result)

        return result


    # WRITE MULTIPLE
    # Request:  device(byte), function(byte=0x10), starting_address(word), num_bytes(word), num_words(byte), data(words...), crc(word): length: 6 + num_bytes
    # Response: device(byte), function(byte), address(word), num_bytes(word), crc(word): length: 8
    # Exception:device(byte), error(byte=0x90), exception(byte=1-4), crc(word); length: 5
    def write_multiple(self, starting_address, data):
        if not isinstance(starting_address, list):
            raise
        if len(command) != 2:
            raise
        if not isinstance(datum, list):
            raise
        if len(data) != 2:
            raise
        result = nil
        return result


if __name__ == '__main__':
    exit()






