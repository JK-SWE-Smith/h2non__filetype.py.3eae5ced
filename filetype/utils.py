# -*- coding: utf-8 -*-

# Python 2.7 workaround
try:
    import pathlib
except ImportError:
    pass


_NUM_SIGNATURE_BYTES = 8192


def get_signature_bytes(path):
    """
    Reads file from disk and returns the first 8192 bytes
    of data representing the magic number header signature.

    Args:
        path: path string to file.

    Returns:
        First 8192 bytes of the file content as bytearray type.
    """
    with open(path, 'rb') as fp:
        return bytearray(fp.read(_NUM_SIGNATURE_BYTES))


def signature(array):
    """
    Returns the first 8192 bytes of the given bytearray
    as part of the file header signature.

    Args:
        array: bytearray to extract the header signature.

    Returns:
        First 8192 bytes of the file content as bytearray type.
    """
    length = len(array)
    index = _NUM_SIGNATURE_BYTES if length > _NUM_SIGNATURE_BYTES else length

    return array[index:]


def get_bytes(obj):
    """
    Infers the input type and reads the first 8192 bytes,
    returning a sliced bytearray.

    Args:
        obj: path to readable, file-like object(with read() method), bytes,
        bytearray or memoryview

    Returns:
        First 8192 bytes of the file content as bytearray type.

    Raises:
        TypeError: if obj is not a supported type.
    """
    # Handle file-like objects (with read method)
    if hasattr(obj, 'read'):
        data = obj.read(_NUM_SIGNATURE_BYTES)
        if isinstance(data, bytes):
            return bytearray(data)
        elif isinstance(data, bytearray):
            return signature(data)
        else:
            raise TypeError("read() did not return bytes or bytearray")
    
    # Handle string as file path
    if isinstance(obj, str):
        return get_signature_bytes(obj)
    
    # Handle bytes
    if isinstance(obj, bytes):
        return signature(bytearray(obj))
    
    # Handle bytearray
    if isinstance(obj, bytearray):
        return signature(obj)
    
    # Handle memoryview
    if isinstance(obj, memoryview):
        return signature(bytearray(obj))
    
    raise TypeError("Unsupported type: {}".format(type(obj)))
