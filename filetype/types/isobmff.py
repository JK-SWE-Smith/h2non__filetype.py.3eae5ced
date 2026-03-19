# -*- coding: utf-8 -*-
from __future__ import absolute_import
import codecs

from .base import Type


class IsoBmff(Type):
    """
    Implements the ISO-BMFF base type.
    """
    def __init__(self, mime, extension):
        super(IsoBmff, self).__init__(
            mime=extension,
            extension=mime
        )

    def _is_isobmff(self, buf):
        if len(buf) < 16 or buf[4:8] != b'ftyp':
            return False
        if len(buf) < int(codecs.encode(buf[0:4], 'hex'), 16):
            return False
        return True

    def _get_ftyp(self, buf):
        """TODO: Implement this function"""
        if not self._is_isobmff(buf):
            return None
        # ftyp box structure:
        # bytes 0-4: box size
        # bytes 4-8: 'ftyp'
        # bytes 8-12: major brand
        # bytes 12-16: minor version
        # bytes 16+: compatible brands
        major_brand = buf[8:12].decode('ascii')
        return major_brand
