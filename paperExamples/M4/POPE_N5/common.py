from pathlib import Path
from fractions import Fraction as Q
import json, struct, zlib
ROOT = Path(__file__).resolve().parent

def elements(data):
    pos = 0
    while pos < len(data):
        tag, size = struct.unpack_from('<II', data, pos)
        if tag >> 16:
            yield tag & 65535, data[pos+4:pos+4+(tag>>16)]
            pos += 8
        else:
            yield tag, data[pos+8:pos+8+size]
            pos += 8 + (size if tag == 15 else (size+7)//8*8)

def measurements():
    data = (ROOT/'datasets.mat').read_bytes()
    assert data[126:128] == b'IM'
    for kind, payload in elements(data[128:]):
        matrices = elements(zlib.decompress(payload)) if kind == 15 else [(kind,payload)]
        for typ, matrix in matrices:
            assert typ == 14
            flags, shape, name, *values = list(elements(matrix))
            if name[1] == b'N5_snr0':
                assert struct.unpack('<ii',shape[1]) in ((5,1),(1,5))
                assert len(values)==1 and values[0][0]==9
                return list(map(Q,struct.unpack('<5d', values[0][1])))
    raise ValueError('Missing N5_snr0')

def save(path, value):
    path.write_text(json.dumps(value, indent=2, default=str), encoding='utf-8')

def submit(folder, a, z):
    import sys, subprocess
    save(folder/'witness.json',dict(a=list(map(str,a)),z=list(map(str,z))))
    subprocess.run([sys.executable,str(ROOT/'verify.py'),str(folder)],check=True)

