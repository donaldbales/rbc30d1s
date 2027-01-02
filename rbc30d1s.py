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

class ConfigurationData:
    system_voltage_setting_and_detected_voltage = "0 and 0"
    backup_battery_type                         = 0
    overvoltage_threshold                       = 0
    charging_limit_voltage                      = 0
    equalization_charging_voltage               = 0
    boost_charging_voltage                      = 0
    float_charging_voltage                      = 0
    boost_charging_return_voltage               = 0
    over_discharge_return_voltage               = 0
    undervoltage_warning_voltage                = 0
    over_discharge_voltage                      = 0
    discharge_limit_voltage                     = 0
    over_discharge_delay_time                   = 0
    equalization_charging_time                  = 0
    boost_charging_time                         = 0
    equalization_charging_interval              = 0
    temperature_compensation_coefficient        = 0
    reverse_charging_judgment_voltage           = 0
    solar_low_power_cutoff_current              = 0
       
    def __init__(self,
        system_voltage_setting_and_detected_voltage,
        backup_battery_type,
        overvoltage_threshold,
        charging_limit_voltage,
        equalization_charging_voltage,
        boost_charging_voltage,
        float_charging_voltage,
        boost_charging_return_voltage,
        over_discharge_return_voltage,
        undervoltage_warning_voltage,
        over_discharge_voltage,
        discharge_limit_voltage,
        over_discharge_delay_time,
        equalization_charging_time,
        boost_charging_time,
        equalization_charging_interval,
        temperature_compensation_coefficient,
        reverse_charging_judgment_voltage,
        solar_low_power_cutoff_current):
        self.system_voltage_setting_and_detected_voltage  = system_voltage_setting_and_detected_voltage
        self.backup_battery_type                          = backup_battery_type
        self.overvoltage_threshold                        = overvoltage_threshold
        self.charging_limit_voltage                       = charging_limit_voltage
        self.equalization_charging_voltage                = equalization_charging_voltage
        self.boost_charging_voltage                       = boost_charging_voltage
        self.float_charging_voltage                       = float_charging_voltage
        self.boost_charging_return_voltage                = boost_charging_return_voltage
        self.over_discharge_return_voltage                = over_discharge_return_voltage
        self.undervoltage_warning_voltage                 = undervoltage_warning_voltage
        self.over_discharge_voltage                       = over_discharge_voltage
        self.discharge_limit_voltage                      = discharge_limit_voltage
        self.over_discharge_delay_time                    = over_discharge_delay_time
        self.equalization_charging_time                   = equalization_charging_time
        self.boost_charging_time                          = boost_charging_time
        self.equalization_charging_interval               = equalization_charging_interval
        self.temperature_compensation_coefficient         = temperature_compensation_coefficient
        self.reverse_charging_judgment_voltage            = reverse_charging_judgment_voltage
        self.solar_low_power_cutoff_current               = solar_low_power_cutoff_current
    def __str__(self):
        return f"ConfigurationData(\n" \
            f"system_voltage_setting_and_detected_voltage: {self.system_voltage_setting_and_detected_voltage}\n" \
            f"backup_battery_type:                         {self.backup_battery_type}\n" \
            f"overvoltage_threshold:                       {self.overvoltage_threshold}\n" \
            f"charging_limit_voltage:                      {self.charging_limit_voltage}\n" \
            f"equalization_charging_voltage:               {self.equalization_charging_voltage}\n" \
            f"boost_charging_voltage:                      {self.boost_charging_voltage}\n" \
            f"float_charging_voltage:                      {self.float_charging_voltage}\n" \
            f"boost_charging_return_voltage:               {self.boost_charging_return_voltage}\n" \
            f"over_discharge_return_voltage:               {self.over_discharge_return_voltage}\n" \
            f"undervoltage_warning_voltage:                {self.undervoltage_warning_voltage}\n" \
            f"over_discharge_voltage:                      {self.over_discharge_voltage}\n" \
            f"discharge_limit_voltage:                     {self.discharge_limit_voltage}\n" \
            f"over_discharge_delay_time:                   {self.over_discharge_delay_time}\n" \
            f"equalization_charging_time:                  {self.equalization_charging_time}\n" \
            f"boost_charging_time:                         {self.boost_charging_time}\n" \
            f"equalization_charging_interval:              {self.equalization_charging_interval}\n" \
            f"temperature_compensation_coefficient:        {self.temperature_compensation_coefficient}\n" \
            f"reverse_charging_judgment_voltage:           {self.reverse_charging_judgment_voltage}\n" \
            f"solar_low_power_cutoff_current:              {self.solar_low_power_cutoff_current})\n"

class DynamicData:
    backup_battery_soc                        = 0
    backup_battery_voltage                    = 0
    total_charging_current                    = 0
    generator_voltage                         = 0
    generator_charging_current                = 0
    generator_charging_power                  = 0
    solar_panel_voltage                       = 0
    solar_panel_current                       = 0
    solar_charging_power                      = 0
    daily_minimum_backup_battery_voltage      = 0
    daily_maximum_backup_battery_voltage      = 0
    daily_maximum_charging_current            = 0
    daily_maximum_charging_power              = 0
    daily_charging_amp_hours                  = 0
    daily_power_generation                    = 0
    total_operation_days                      = 0
    total_backup_battery_over_discharge_times = 0
    total_backup_battery_fully                = 0
    total_backup_battery_charging_amp_hours   = 0
    cumulative_power_generation               = 0
    low_8_bits_charging_status                = 0
    high_16_bits_fault                        = 0
    low_16_bits_fault                         = 0
    actual_charging_power_at_charger_output   = 0
    charging_status_monitoring                = 0
    ignition_signal_line_status               = 0

    def __init__(self,
        backup_battery_soc,
        backup_battery_voltage,
        total_charging_current,
        generator_voltage,
        generator_charging_current,
        generator_charging_power,
        solar_panel_voltage,
        solar_panel_current,
        solar_charging_power,
        daily_minimum_backup_battery_voltage,
        daily_maximum_backup_battery_voltage,
        daily_maximum_charging_current,
        daily_maximum_charging_power,
        daily_charging_amp_hours,
        daily_power_generation,
        total_operation_days,
        total_backup_battery_over_discharge_times,
        total_backup_battery_fully,
        total_backup_battery_charging_amp_hours,
        cumulative_power_generation,
        low_8_bits_charging_status,
        high_16_bits_fault,
        low_16_bits_fault,
        actual_charging_power_at_charger_output,
        charging_status_monitoring,
        ignition_signal_line_status):
        self.backup_battery_soc                        = backup_battery_soc
        self.backup_battery_voltage                    = backup_battery_voltage
        self.total_charging_current                    = total_charging_current
        self.generator_voltage                         = generator_voltage
        self.generator_charging_current                = generator_charging_current
        self.generator_charging_power                  = generator_charging_power
        self.solar_panel_voltage                       = solar_panel_voltage
        self.solar_panel_current                       = solar_panel_current
        self.solar_charging_power                      = solar_charging_power
        self.daily_minimum_backup_battery_voltage      = daily_minimum_backup_battery_voltage
        self.daily_maximum_backup_battery_voltage      = daily_maximum_backup_battery_voltage
        self.daily_maximum_charging_current            = daily_maximum_charging_current
        self.daily_maximum_charging_power              = daily_maximum_charging_power
        self.daily_charging_amp_hours                  = daily_charging_amp_hours
        self.daily_power_generation                    = daily_power_generation
        self.total_operation_days                      = total_operation_days
        self.total_backup_battery_over_discharge_times = total_backup_battery_over_discharge_times
        self.total_backup_battery_fully                = total_backup_battery_fully
        self.total_backup_battery_charging_amp_hours   = total_backup_battery_charging_amp_hours
        self.cumulative_power_generation               = cumulative_power_generation
        self.low_8_bits_charging_status                = low_8_bits_charging_status
        self.high_16_bits_fault                        = high_16_bits_fault
        self.low_16_bits_fault                         = low_16_bits_fault
        self.actual_charging_power_at_charger_output   = actual_charging_power_at_charger_output
        self.charging_status_monitoring                = charging_status_monitoring
        self.ignition_signal_line_status               = ignition_signal_line_status

    def __str__(self):
        return f"DynamicData(\n" \
            f"backup_battery_soc:                        {self.backup_battery_soc}\n" \
            f"backup_battery_voltage:                    {self.backup_battery_voltage}\n" \
            f"total_charging_current:                    {self.total_charging_current}\n" \
            f"generator_voltage:                         {self.generator_voltage}\n" \
            f"generator_charging_current:                {self.generator_charging_current}\n" \
            f"generator_charging_power:                  {self.generator_charging_power}\n" \
            f"solar_panel_voltage:                       {self.solar_panel_voltage}\n" \
            f"solar_panel_current:                       {self.solar_panel_current}\n" \
            f"solar_charging_power:                      {self.solar_charging_power}\n" \
            f"daily_minimum_backup_battery_voltage:      {self.daily_minimum_backup_battery_voltage}\n" \
            f"daily_maximum_backup_battery_voltage:      {self.daily_maximum_backup_battery_voltage}\n" \
            f"daily_maximum_charging_current:            {self.daily_maximum_charging_current}\n" \
            f"daily_maximum_charging_power:              {self.daily_maximum_charging_power}\n" \
            f"daily_charging_amp_hours:                  {self.daily_charging_amp_hours}\n" \
            f"daily_power_generation:                    {self.daily_power_generation}\n" \
            f"total_operation_days:                      {self.total_operation_days}\n" \
            f"total_backup_battery_over_discharge_times: {self.total_backup_battery_over_discharge_times}\n" \
            f"total_backup_battery_fully:                {self.total_backup_battery_fully}\n" \
            f"total_backup_battery_charging_amp_hours:   {self.total_backup_battery_charging_amp_hours}\n" \
            f"cumulative_power_generation:               {self.cumulative_power_generation}\n" \
            f"low_8_bits_charging_status:                {self.low_8_bits_charging_status}\n" \
            f"high_16_bits_fault:                        {self.high_16_bits_fault}\n" \
            f"low_16_bits_fault:                         {self.low_16_bits_fault}\n" \
            f"actual_charging_power_at_charger_output:   {self.actual_charging_power_at_charger_output}\n" \
            f"charging_status_monitoring:                {self.charging_status_monitoring}\n" \
            f"ignition_signal_line_status:               {self.ignition_signal_line_status})\n"

class HistoricalData:
    minimum_battery_voltage = 0
    maximum_battery_voltage = 0
    maximum_charging_current = 0
    maximum_charging_power = 0
    daily_charging_ah = 0
    daily_charging_wh = 0

    def __init__(self,
        minimum_battery_voltage,
        maximum_battery_voltage,
        maximum_charging_current,
        maximum_charging_power,
        daily_charging_ah,
        daily_charging_wh):
        self.minimum_battery_voltage  = minimum_battery_voltage
        self.maximum_battery_voltage  = maximum_battery_voltage
        self.maximum_charging_current = maximum_charging_current
        self.maximum_charging_power   = maximum_charging_power
        self.daily_charging_ah        = daily_charging_ah
        self.daily_charging_wh        = daily_charging_wh

    def __str__(self):
        return f"HistoricalData(\n" \
            f"minimum_battery_voltage:  {self.minimum_battery_voltage}\n" \
            f"maximum_battery_voltage:  {self.maximum_battery_voltage}\n" \
            f"maximum_charging_current: {self.maximum_charging_current}\n" \
            f"maximum_charging_power:   {self.maximum_charging_power}\n" \
            f"daily_charging_ah:        {self.daily_charging_ah}\n" \
            f"daily_charging_wh:        {self.daily_charging_wh}\n"

class HistoricalDataWithTimestamp:
    year = 0
    month = 0
    day = 0
    minimum_battery_voltage = 0
    maximum_battery_voltage = 0
    maximum_charging_current = 0
    maximum_charging_power = 0
    daily_charging_ah = 0
    daily_charging_wh = 0

    def __init__(self,
        year,
        month,
        day,
        minimum_battery_voltage,
        maximum_battery_voltage,
        maximum_charging_current,
        maximum_charging_power,
        daily_charging_ah,
        daily_charging_wh):
        self.year                     = year
        self.month                    = month
        self.day                      = day
        self.minimum_battery_voltage  = minimum_battery_voltage
        self.maximum_battery_voltage  = maximum_battery_voltage
        self.maximum_charging_current = maximum_charging_current
        self.maximum_charging_power   = maximum_charging_power
        self.daily_charging_ah        = daily_charging_ah
        self.daily_charging_wh        = daily_charging_wh

    def __str__(self):
        return f"HistoricalDataWithTimestamp(\n" \
            f"year:                     {self.year}\n" \
            f"month:                    {self.month}\n" \
            f"day:                      {self.day}\n" \
            f"minimum_battery_voltage:  {self.minimum_battery_voltage}\n" \
            f"maximum_battery_voltage:  {self.maximum_battery_voltage}\n" \
            f"maximum_charging_current: {self.maximum_charging_current}\n" \
            f"maximum_charging_power:   {self.maximum_charging_power}\n" \
            f"daily_charging_ah:        {self.daily_charging_ah}\n" \
            f"daily_charging_wh:        {self.daily_charging_wh}\n"

class Rbc30d1s:
    # Protocol Delay
    DELIMITER                                    = 1

    # Any Device

    DEVICE                                       = [0xFF]

    # Error Codes

    ERROR_FRAME                                  = [0x80]
    ERROR_READ                                   = [0x83]
    ERROR_WRITE                                  = [0x86]
    ERROR_WRITE_CONTINUOUS                       = [0x90]
    ERROR_RESTORE_DEFAULTS                       = [0xF8]
    ERROR_CLEAR_HISTORY                          = [0xF9]

    # Function Codes

    FUNCTION_READ                                = [0x03]
    FUNCTION_WRITE                               = [0x06]
    FUNCTION_WRITE_CONTINUOUS                    = [0x10]
    FUNCTION_RESTORE_DEFAULTS                    = [0x78]
    FUNCTION_CLEAR_HISTORY                       = [0x79]

    # Starting Address
    # Read Only
    BACKUP_BATTERY_SOC                           = [0x01, 0x00]
    BACKUP_BATTERY_VOLTAGE                       = [0x01, 0x01]
    TOTAL_CHARGING_CURRENT                       = [0x01, 0x02]
    GENERATOR_VOLTAGE                            = [0x01, 0x04]
    GENERATOR_CHARGING_CURRENT                   = [0x01, 0x05]
    GENERATOR_CHARGING_POWER                     = [0x01, 0x06]
    SOLAR_PANEL_VOLTAGE                          = [0x01, 0x07]
    SOLAR_PANEL_CURRENT                          = [0x01, 0x08]
    SOLAR_CHARGING_POWER                         = [0x01, 0x09]
    DAILY_MINIMUM_BACKUP_BATTERY_VOLTAGE         = [0x01, 0x0B]
    DAILY_MAXIMUM_BACKUP_BATTERY_VOLTAGE         = [0x01, 0x0C]
    DAILY_MAXIMUM_CHARGING_CURRENT               = [0x01, 0x0D]
    DAILY_MAXIMUM_CHARGING_POWER                 = [0x01, 0x0F]
    DAILY_CHARGING_AMP_HOURS                     = [0x01, 0x11]
    DAILY_POWER_GENERATION                       = [0x01, 0x13]
    TOTAL_OPERATION_DAYS                         = [0x01, 0x15]
    TOTAL_BACKUP_BATTERY_OVER_DISCHARGE_TIMES    = [0x01, 0x16]
    TOTAL_BACKUP_BATTERY_FULLY                   = [0x01, 0x17]
    TOTAL_BACKUP_BATTERY_CHARGING_AMP_HOURS      = [0x01, 0x18]
    CUMULATIVE_POWER_GENERATION                  = [0x01, 0x1C]
    LOW_8_BITS_CHARGING_STATUS                   = [0x01, 0x20]
    HIGH_16_BITS_FAULT                           = [0x01, 0x21]
    LOW_16_BITS_FAULT                            = [0x01, 0x22]
    ACTUAL_CHARGING_POWER_AT_CHARGER_OUTPUT      = [0x01, 0x24]
    CHARGING_STATUS_MONITORING                   = [0x01, 0x25]
    IGNITION_SIGNAL_LINE_STATUS                  = [0x01, 0x26]
    # Read/Write
    SYSTEM_VOLTAGE_SETTING_AND_DETECTED_VOLTAGE  = [0xE0, 0x03]
    BACKUP_BATTERY_TYPE                          = [0xE0, 0x04]
    OVERVOLTAGE_THRESHOLD                        = [0xE0, 0x05]
    CHARGING_LIMIT_VOLTAGE                       = [0xE0, 0x06]
    EQUALIZATION_CHARGING_VOLTAGE                = [0xE0, 0x07]
    BOOST_CHARGING_VOLTAGE                       = [0xE0, 0x08]
    FLOAT_CHARGING_VOLTAGE                       = [0xE0, 0x09]
    BOOST_CHARGING_RETURN_VOLTAGE                = [0xE0, 0x0A]
    OVER_DISCHARGE_RETURN_VOLTAGE                = [0xE0, 0x0B]
    UNDERVOLTAGE_WARNING_VOLTAGE                 = [0xE0, 0x0C]
    OVER_DISCHARGE_VOLTAGE                       = [0xE0, 0x0D]
    DISCHARGE_LIMIT_VOLTAGE                      = [0xE0, 0x0E]
    OVER_DISCHARGE_DELAY_TIME                    = [0xE0, 0x10]
    EQUALIZATION_CHARGING_TIME                   = [0xE0, 0x11]
    BOOST_CHARGING_TIME                          = [0xE0, 0x12]
    EQUALIZATION_CHARGING_INTERVAL               = [0xE0, 0x13]
    TEMPERATURE_COMPENSATION_COEFFICIENT         = [0xE0, 0x14]
    REVERSE_CHARGING_JUDGMENT_VOLTAGE            = [0xE0, 0x20]
    SOLAR_LOW_POWER_CUTOFF_CURRENT               = [0xE0, 0x38]
    # Historical Data
    HISTORICAL_DATA                              = [0xF0, 0x00]
    HISTORICAL_DATA_WITH_TIMESTAMP               = [0xF8, 0x00]

    def __init__(self, port, baud_rate):
        try:
            self.connection = serial.Serial(port, baud_rate, timeout=5)
            
        except Exception as e:
            print(e)
            exit(1)

        self.connection.flushInput()
        self.connection.flushOutput()
        self.calculator = Calculator(Crc16.MODBUS)

    def append_checksum(self, command):
        crc = self.calculator.checksum(command)
        bites = crc.to_bytes(2, byteorder=sys.byteorder, signed=False)
        result = command
        result.append(bites[0])
        result.append(bites[1])
        return result

    def verify_checksum(self, response):
        #print(response)
        response_body = response[0:(len(response) - 2)]
        #print(response_body)
        response_crc = response[(len(response) - 2):(len(response))]
        #print(response_crc)
        crc = self.calculator.checksum(response_body)
        #print(crc)
        bites = crc.to_bytes(2, byteorder=sys.byteorder, signed=False)
        #print(bites)
        if response_crc == bites:
            return True
        else:
            return False

    #
    # Exception code description:
    # 01H: Unsupported function code
    # 02H: Incorrect PDU starting address or PDU starting address + data length exceeds legal range
    # 03H: Data for reading registers or writing registers is too long
    # 04H: Client failed to read or write registers
    # 05H: Incorrect checksum in server data
    #
    def exception_message(self, exception_code):
        if   exception_code == 1:
            return "Unsupported function code."
        elif exception_code == 2:
            return "Incorrect PDU starting address or PDU starting address + data length exceeds legal range."
        elif exception_code == 3:
            return "Data for reading registers or writing registers is too long."
        elif exception_code == 4:
            return "Client failed to read or write registers."
        elif exception_code == 5:
            return "Incorrect checksum in server data."
        else:
            return "Unknown exception code " + str(exception_code) + "."

    # READ
    # Request:  device(byte), function(byte=0x03), address(word), num_words(word), crc(word): length: 8
    # Response: device(byte), function(byte), length(byte), data(word,,,), crc(word): length: 7
    # Exception:device(byte), error(byte=0x83), exception(byte=1-4), crc(word)
    def read(self, starting_address):
        if not isinstance(starting_address, list):
            raise RuntimeError("starting_address is not a list")
        if len(starting_address) != 2:
            raise RuntimeError("starting_address is not two bytes")
        # NOTE: Fix this to handle the two fullword PDUs
        #    TOTAL_BACKUP_BATTERY_CHARGING_AMP_HOURS
        #    CUMULATIVE_POWER_GENERATION
        # NOTE: Fix this to handle SYSTEM_VOLTAGE_SETTING_AND_DETECTED_VOLTAGE
        num_words = [0x00, 0x01]
        if (starting_address == self.TOTAL_BACKUP_BATTERY_CHARGING_AMP_HOURS or
            starting_address == self.CUMULATIVE_POWER_GENERATION):
            num_words = [0x00, 0x02]
        command = bytearray(self.DEVICE + self.FUNCTION_READ + starting_address + num_words)
        self.connection.write(self.append_checksum(command))
        #print(command)
        time.sleep(self.DELIMITER)
        response = self.connection.read_all()
        #print("          " + repr(bytes(response)))
        if self.verify_checksum(response):
            if   (response[0] == command[0] and
                  response[1] == command[1]):
                if (starting_address  == self.TOTAL_BACKUP_BATTERY_CHARGING_AMP_HOURS or
                    starting_address  == self.CUMULATIVE_POWER_GENERATION):
                    result = int.from_bytes(bytes([response[3], response[4], response[5], response[6]]))
                elif starting_address == self.SYSTEM_VOLTAGE_SETTING_AND_DETECTED_VOLTAGE:
                    detected_voltage       = int.from_bytes(bytes([response[3]]))
                    system_voltage_setting = int.from_bytes(bytes([response[4]]))
                    result                 = f"{system_voltage_setting} and {detected_voltage}"
                else:
                    result = int.from_bytes(bytes([response[3], response[4]]))
                print(result)
            elif (response[0] == command[0] and
                  response[1] == self.ERROR_READ):
                result = nil
                exception_code = int.from_bytes(bytes([response[2]]))
                print(self.exception_message(exception_code))
            else:
                raise RuntimeError("read error")
        else:
            raise RuntimeError("checksum error")

        return result

    # READ ALL THE CONFIGURATION DATA
    # Request:  device(byte), function(byte=0x03), address(word), num_words(word), crc(word): length: 8
    # Response: device(byte), function(byte), length(byte), data(word,,,), crc(word): length: 7
    # Exception:device(byte), error(byte=0x83), exception(byte=1-4), crc(word)
    def read_configuration_data(self):
        command = bytearray(self.DEVICE + self.FUNCTION_READ + self.SYSTEM_VOLTAGE_SETTING_AND_DETECTED_VOLTAGE + [0x00, 0x36])
        self.connection.write(self.append_checksum(command))
        #print(command)
        time.sleep(self.DELIMITER)
        response = self.connection.read_all()
        #print("          " + repr(bytes(response)))
        if self.verify_checksum(response):
            if   (response[0] == command[0] and
                  response[1] == command[1] and
                  response[2] == 0x6C):
                #print(f"response length={len(response)}")
                # Starts at 0xE003
                detected_voltage                            = int.from_bytes(bytes([response[3]]))
                system_voltage_setting                      = int.from_bytes(bytes([response[4]]))
                system_voltage_setting_and_detected_voltage = f"{system_voltage_setting} and {detected_voltage}"
                backup_battery_type                         = int.from_bytes(bytes([response[5], response[6]]))
                overvoltage_threshold                       = int.from_bytes(bytes([response[7], response[8]]))
                charging_limit_voltage                      = int.from_bytes(bytes([response[9], response[10]]))
                equalization_charging_voltage               = int.from_bytes(bytes([response[11], response[12]]))
                boost_charging_voltage                      = int.from_bytes(bytes([response[13], response[14]]))
                float_charging_voltage                      = int.from_bytes(bytes([response[15], response[16]]))
                boost_charging_return_voltage               = int.from_bytes(bytes([response[17], response[18]]))
                over_discharge_return_voltage               = int.from_bytes(bytes([response[19], response[20]]))
                undervoltage_warning_voltage                = int.from_bytes(bytes([response[21], response[22]]))
                over_discharge_voltage                      = int.from_bytes(bytes([response[23], response[24]]))
                discharge_limit_voltage                     = int.from_bytes(bytes([response[25], response[26]]))
                # Reserved 27 & 28, 0xE00F
                over_discharge_delay_time                   = int.from_bytes(bytes([response[29], response[30]]))
                equalization_charging_time                  = int.from_bytes(bytes([response[31], response[32]]))
                boost_charging_time                         = int.from_bytes(bytes([response[33], response[34]]))
                equalization_charging_interval              = int.from_bytes(bytes([response[35], response[36]]))
                temperature_compensation_coefficient        = int.from_bytes(bytes([response[37], response[38]]))
                # Reserved 39 and 40, 0xE015
                #          41 and 42
                #          43 and 44
                #          45 and 46
                #          47 and 48
                #          49 and 50
                #          51 and 52
                #          53 and 54
                #          55 and 56
                #          57 and 58
                #          59 and 60
                reverse_charging_judgment_voltage           = int.from_bytes(bytes([response[61], response[62]]))
                # Reserved 63 and 64, 0xE021
                #          65 and 66
                #          67 and 68
                #          69 and 70
                #          71 and 72
                #          73 and 74
                #          75 and 76
                #          77 and 78
                #          79 and 80
                #          81 and 82
                #          83 and 84
                #          85 and 86
                #          87 and 88
                #          89 and 90
                #          91 and 92
                #          93 and 94
                #          95 and 96
                #          97 and 98
                #          99 and 100
                #          101 and 102
                #          103 and 104
                #          105 and 106
                #          107 and 108
                solar_low_power_cutoff_current              = int.from_bytes(bytes([response[109], response[110]]))
                crc                                         = int.from_bytes(bytes([response[111], response[112]]))
                result = ConfigurationData(
                    system_voltage_setting_and_detected_voltage,
                    backup_battery_type,
                    overvoltage_threshold,
                    charging_limit_voltage,
                    equalization_charging_voltage,
                    boost_charging_voltage,
                    float_charging_voltage,
                    boost_charging_return_voltage,
                    over_discharge_return_voltage,
                    undervoltage_warning_voltage,
                    over_discharge_voltage,
                    discharge_limit_voltage,
                    over_discharge_delay_time,
                    equalization_charging_time,
                    boost_charging_time,
                    equalization_charging_interval,
                    temperature_compensation_coefficient,
                    reverse_charging_judgment_voltage,
                    solar_low_power_cutoff_current);
                print(result)
            elif (response[0] == command[0] and
                  response[1] == self.ERROR_READ):
                result = nil
                exception_code = int.from_bytes(bytes([response[2]]))
                print(self.exception_message(exception_code))
            else:
                raise RuntimeError("read error")
        else:
            raise RuntimeError("checksum error")

        return result


    # READ ALL THE DYNAMIC DATA
    # Request:  device(byte), function(byte=0x03), address(word), num_words(word), crc(word): length: 8
    # Response: device(byte), function(byte), length(byte), data(word,,,), crc(word): length: 7
    # Exception:device(byte), error(byte=0x83), exception(byte=1-4), crc(word)
    def read_dynamic_data(self):
        command = bytearray(self.DEVICE + self.FUNCTION_READ + self.BACKUP_BATTERY_SOC + [0x00, 0x27])
        self.connection.write(self.append_checksum(command))
        #print(command)
        time.sleep(self.DELIMITER)
        response = self.connection.read_all()
        #print("          " + repr(bytes(response)))
        if self.verify_checksum(response):
            if   (response[0] == command[0] and
                  response[1] == command[1] and
                  response[2] == 0x4E):
                #print(f"response length={len(response)}")
                backup_battery_soc                        = int.from_bytes(bytes([response[3], response[4]]))
                backup_battery_voltage                    = int.from_bytes(bytes([response[5], response[6]]))
                total_charging_current                    = int.from_bytes(bytes([response[7], response[8]]))
                # Reserved 9 and 10? 0x0103
                generator_voltage                         = int.from_bytes(bytes([response[11], response[12]]))
                generator_charging_current                = int.from_bytes(bytes([response[13], response[14]]))
                generator_charging_power                  = int.from_bytes(bytes([response[15], response[16]]))
                solar_panel_voltage                       = int.from_bytes(bytes([response[17], response[18]]))
                solar_panel_current                       = int.from_bytes(bytes([response[19], response[20]]))
                solar_charging_power                      = int.from_bytes(bytes([response[21], response[22]]))
                # Reserved 23 and 24? 0x010A
                daily_minimum_backup_battery_voltage      = int.from_bytes(bytes([response[25], response[26]]))
                daily_maximum_backup_battery_voltage      = int.from_bytes(bytes([response[27], response[28]]))
                daily_maximum_charging_current            = int.from_bytes(bytes([response[29], response[30]]))
                # Reserved 31 and 32? 0x010E
                daily_maximum_charging_power              = int.from_bytes(bytes([response[33], response[34]]))
                # Reserved 35 and 36? 0x0110
                daily_charging_amp_hours                  = int.from_bytes(bytes([response[37], response[38]]))
                # Reserved 39 and 40? 0x0112
                daily_power_generation                    = int.from_bytes(bytes([response[41], response[42]]))
                # Reserved 43 and 44? 0x0114
                total_operation_days                      = int.from_bytes(bytes([response[45], response[46]]))
                total_backup_battery_over_discharge_times = int.from_bytes(bytes([response[47], response[48]]))
                total_backup_battery_fully                = int.from_bytes(bytes([response[49], response[50]]))
                total_backup_battery_charging_amp_hours   = int.from_bytes(bytes([response[51], response[52], response[53], response[54]]))
                # Reserved 55, 56, 57 and 58? 0x011A
                cumulative_power_generation               = int.from_bytes(bytes([response[59], response[60], response[61], response[62]]))
                # Reserved 63, 64, 65 and 66? 0x011E
                low_8_bits_charging_status                = int.from_bytes(bytes([response[67], response[68]]))
                high_16_bits_fault                        = int.from_bytes(bytes([response[69], response[70]]))
                low_16_bits_fault                         = int.from_bytes(bytes([response[71], response[72]]))
                # Reserved 73 and 74? 0x0123
                actual_charging_power_at_charger_output   = int.from_bytes(bytes([response[75], response[76]]))
                charging_status_monitoring                = int.from_bytes(bytes([response[77], response[78]]))
                ignition_signal_line_status               = int.from_bytes(bytes([response[79], response[80]]))
                crc                                       = int.from_bytes(bytes([response[81], response[82]]))
                result = DynamicData(
                    backup_battery_soc,
                    backup_battery_voltage,
                    total_charging_current,
                    generator_voltage,
                    generator_charging_current,
                    generator_charging_power,
                    solar_panel_voltage,
                    solar_panel_current,
                    solar_charging_power,
                    daily_minimum_backup_battery_voltage,
                    daily_maximum_backup_battery_voltage,
                    daily_maximum_charging_current,
                    daily_maximum_charging_power,
                    daily_charging_amp_hours,
                    daily_power_generation,
                    total_operation_days,
                    total_backup_battery_over_discharge_times,
                    total_backup_battery_fully,
                    total_backup_battery_charging_amp_hours,
                    cumulative_power_generation,
                    low_8_bits_charging_status,
                    high_16_bits_fault,
                    low_16_bits_fault,
                    actual_charging_power_at_charger_output,
                    charging_status_monitoring,
                    ignition_signal_line_status)
                print(result)
            elif (response[0] == command[0] and
                  response[1] == self.ERROR_READ):
                result = nil
                exception_code = int.from_bytes(bytes([response[2]]))
                print(self.exception_message(exception_code))
            else:
                raise RuntimeError("read error")
        else:
            raise RuntimeError("checksum error")

        return result

    # READ HISTORY
    # Request:  device(byte), function(byte=0x03), address(word), num_words(word), crc(word): length: 8
    # Response: device(byte), function(byte), length(byte), data(word,,,), crc(word): length: 7
    # Exception:device(byte), error(byte=0x83), exception(byte=1-4), crc(word)
    def read_historical_data(self, days_ago):
        if not isinstance(days_ago, int):
            raise RuntimeError("days_ago is not an integer")

        offset = self.HISTORICAL_DATA[1] + days_ago
        bites = offset.to_bytes(2, byteorder=sys.byteorder, signed=False)
        starting_address = [self.HISTORICAL_DATA[0], bites[1]]
        command = bytearray(self.DEVICE + self.FUNCTION_READ + starting_address + [0x00, 0x0A])
        self.connection.write(self.append_checksum(command))
        #print(command)
        time.sleep(self.DELIMITER)
        response = self.connection.read_all()
        #print("          " + repr(bytes(response)))
        if self.verify_checksum(response):
            if   (response[0] == command[0] and
                  response[1] == command[1] and
                  response[2] == 0x14):
                minimum_battery_voltage = int.from_bytes(bytes([response[3], response[4]]))
                maximum_battery_voltage = int.from_bytes(bytes([response[5], response[6]]))
                maximum_charging_current = int.from_bytes(bytes([response[7], response[8]]))
                # Reserved 9 and 10
                maximum_charging_power = int.from_bytes(bytes([response[11], response[12]]))
                # Reserved 13 and 14
                daily_charging_ah = int.from_bytes(bytes([response[15], response[16]]))
                # Reserved 17 and 18
                daily_charging_wh = int.from_bytes(bytes([response[19], response[20]]))
                # Reserved 21 ans 22
                result = HistoricalData(
                    minimum_battery_voltage,
                    maximum_battery_voltage,
                    maximum_charging_current,
                    maximum_charging_power,
                    daily_charging_ah,
                    daily_charging_wh)
                print(result)
            elif (response[0] == command[0] and
                  response[1] == self.ERROR_READ):
                result = nil
                exception_code = int.from_bytes(bytes([response[2]]))
                print(self.exception_message(exception_code))
            else:
                raise RuntimeError("read error")
        else:
            RuntimeError("checksum error")

        return result

    # READ HISTORY WITH TIMESTAMP
    # Request:  device(byte), function(byte=0x03), address(word), num_words(word), crc(word): length: 8
    # Response: device(byte), function(byte), length(byte), data(word,,,), crc(word): length: 7
    # Exception:device(byte), error(byte=0x83), exception(byte=1-4), crc(word)
    def read_historical_data_with_timestamp(self, days_ago):
        if not isinstance(days_ago, int):
            raise RuntimeError("days_ago is not an integer")
        offset = self.HISTORICAL_DATA_WITH_TIMESTAMP[1] + days_ago
        bites = offset.to_bytes(2, byteorder=sys.byteorder, signed=False)
        starting_address = [self.HISTORICAL_DATA_WITH_TIMESTAMP[0], bites[1]]
        command = bytearray(self.DEVICE + self.FUNCTION_READ + starting_address + [0x00, 0x0C])
        self.connection.write(self.append_checksum(command))
        #print(command)
        time.sleep(self.DELIMITER)
        response = self.connection.read_all()
        #print("          " + repr(bytes(response)))
        if self.verify_checksum(response):
            if   (response[0] == command[0] and
                  response[1] == command[1] and
                  response[2] == 0x18):
                year = int.from_bytes(bytes([response[3], response[4]]))
                month = int.from_bytes(bytes([response[5]]))
                day = int.from_bytes(bytes([response[6]]))
                minimum_battery_voltage = int.from_bytes(bytes([response[7], response[8]]))
                maximum_battery_voltage = int.from_bytes(bytes([response[9], response[10]]))
                maximum_charging_current = int.from_bytes(bytes([response[11], response[12]]))
                # Reserved 13 and 14
                maximum_charging_power = int.from_bytes(bytes([response[15], response[16]]))
                # Reserved 17 and 18
                daily_charging_ah = int.from_bytes(bytes([response[19], response[20]]))
                # Reserved 21 and 22
                daily_charging_wh = int.from_bytes(bytes([response[23], response[24]]))
                # Reserved 25 and 26
                result = HistoricalDataWithTimestamp(
                    year,
                    month,
                    day,
                    minimum_battery_voltage,
                    maximum_battery_voltage,
                    maximum_charging_current,
                    maximum_charging_power,
                    daily_charging_ah,
                    daily_charging_wh)
                print(result)
            elif (response[0] == command[0] and
                  response[1] == self.ERROR_READ):
                result = nil
                exception_code = int.from_bytes(bytes([response[2]]))
                print(self.exception_message(exception_code))
            else:
                raise RuntimeError("read error")
        else:
            raise RuntimeError("checksum error")

        return result

    # WRITE
    # Request:  device(byte), function(byte=0x06), address(word), data(word), crc(word): length: 8
    # Response: device(byte), function(byte), address(word), data(word), crc(word): length: 8
    # Exception:device(byte), error(byte=0x86), exception(byte=1-4), crc(word)
    def write(self, starting_address, datum):
        if not isinstance(starting_address, list):
            raise RuntimeError
        if len(starting_address) != 2:
            raise
        if not isinstance(datum, list):
            raise
        if len(datum) != 2:
            raise
        command = bytearray(self.DEVICE + self.FUNCTION_WRITE + starting_address + datum)
        self.connection.write(self.append_checksum(command))
        print(command)
        time.sleep(self.DELIMITER)
        response = self.connection.read_all()
        print("          " + repr(bytes(response)))
        if self.verify_checksum(response):
            if   (response[0] == command[0] and
                  response[1] == command[1]):
                result = True
            elif (response[0] == command[0] and
                  response[1] == self.ERROR_WRITE):
                result = False
                exception_code = int.from_bytes(bytes([response[2]]))
                print(self.exception_message(exception_code))
            else:
                raise RuntimeError("read error")
        else:
            raise RuntimeError("checksum error")

        return result

    # WRITE CONTINUOUS
    # Request:  device(byte), function(byte=0x10), starting_address(word), num_bytes(word), num_words(byte), data(words...), crc(word): length: 7 + num_bytes
    # Response: device(byte), function(byte), address(word), num_bytes(word), crc(word): length: 8
    # Exception:device(byte), error(byte=0x90), exception(byte=1-4), crc(word); length: 5
    def write_continuous(self, starting_address, data):
        if not isinstance(starting_address, list):
            raise RuntimeError("starting_address is not a list")
        if len(starting_address) != 2:
            raise RuntimeError("starting_address is not two bytes")
        if not isinstance(data, list):
            raise RuntimeError("data is not a list")
        num_words = list(int(len(data) / 2).to_bytes(2))
        num_bites = list(int(len(data)).to_bytes(1))
        command = bytearray(self.DEVICE + self.FUNCTION_WRITE_CONTINUOUS + starting_address + num_words + num_bites + data)
        self.connection.write(self.append_checksum(command))
        print(command)
        time.sleep(self.DELIMITER)
        response = self.connection.read_all()
        print("          " + repr(bytes(response)))
        if self.verify_checksum(response):
            if   (response[0] == command[0] and
                  response[1] == command[1]):
                result = True
            elif (response[0] == command[0] and
                  response[1] == self.ERROR_WRITE_CONTINUOUS):
                result = False
                exception_code = int.from_bytes(bytes([response[2]]))
                print(self.exception_message(exception_code))
            else:
                raise RuntimeError("read error")
        else:
            raise RuntimeError("checksum error")

        return result

if __name__ == '__main__':
    exit()






