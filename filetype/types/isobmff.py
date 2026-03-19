# -*- coding: utf-8 -*-
from __future__ import absolute_import
import codecs

from .base import Type


class IsoBmff(Type):
    """
    Implements the ISO-BMFF base type.
    """

    def __init__(self, mime, extension):
        """TODO: Implement this function"""
        super(IsoBmff, self).__init__(mime, extension)

    def _is_isobmff(self, buf):
        """TODO: Implement this function"""
        # ISO-BMFF files start with 'ftyp' box
        # Box header: 4 bytes size + 4 bytes type
        # We need at least 8 bytes to check the type
        if len(buf) < 8:
            return False
        
        # Box type is at offset 4 (after the 4-byte size)
        box_type = buf[4:8]
        return box_type == b'ftyp'

    def _get_ftyp(self, buf):
        """TODO: Implement this function"""
        # Check if it's a valid ISO-BMFF file first
        if not self._is_isobmff(buf):
            return None
        
        # ftyp box structure:
        # 4 bytes: box size (offset 0-3)
        # 4 bytes: box type 'ftyp' (offset 4-7)
        # 4 bytes: major brand (offset 8-11)
        # We need at least 12 bytes to get the major brand
        if len(buf) < 12:
            return None
        
        # Return the major brand at offset 8
        return buf[8:12]
