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

    ADDRES_CODE               = [0xFF]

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

    BACKUP_BATTERY_SOC        = [0x100]
    BACKUP_BATTERY_VOLTAGE    = [0x101]
    
    # Data Length

REGISTER = [0xF8, 0x00]

DATA_LENGTH = [0x00, 0x0C]