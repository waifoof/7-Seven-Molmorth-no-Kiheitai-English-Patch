#!/usr/bin/env python3
"""apply_patch.py - English translation patch for "7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00)" (PS2, SLPS-25025).

Usage:
    python3 apply_patch.py seven_en.molpatch "7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00).iso" "Seven (English).iso"

The source can also be a folder holding the extracted disc files (SYSTEM.CNF, SLPS_250.25, CDIMAGE.BIN, ...).
Needs only Python 3.8+ (no extra packages). The original image is never modified. Every source file is checked
(MD5) before patching and every result file after patching. Building the new image needs ~1.8 GB of free disk space.
"""
import os, sys, json, zlib, struct, hashlib, time

SECTOR = 2048
MAGIC = b'MOLPATCH1\0'

# ---------------------------------------------------------------- reading the source disc
class IsoSource:
    def __init__(self, path):
        self.f = open(path, 'rb'); self.files = {}
        self.f.seek(16 * SECTOR); pvd = self.f.read(SECTOR)
        if pvd[1:6] != b'CD001': raise SystemExit('not an ISO9660 image: ' + path)
        root = pvd[156:190]
        lba, size = struct.unpack_from('<I', root, 2)[0], struct.unpack_from('<I', root, 10)[0]
        self.f.seek(lba * SECTOR); d = self.f.read(size); o = 0
        while o < len(d):
            ln = d[o]
            if ln == 0: o = (o // SECTOR + 1) * SECTOR; continue
            ext, sz, flags, nl = struct.unpack_from('<I', d, o + 2)[0], struct.unpack_from('<I', d, o + 10)[0], d[o + 25], d[o + 32]
            name = d[o + 33:o + 33 + nl].decode('ascii', 'replace').split(';')[0].upper()
            if not flags & 2 and name not in ('\0', '\1'): self.files[name] = (ext * SECTOR, sz)
            o += ln
    def size(self, n): return self.files[n][1]
    def read(self, n, off, ln):
        base, sz = self.files[n]; self.f.seek(base + off); return self.f.read(min(ln, sz - off))

class DirSource:
    def __init__(self, path):
        self.p = path; self.files = {fn.upper(): os.path.join(path, fn) for fn in os.listdir(path)}
    def size(self, n): return os.path.getsize(self.files[n])
    def read(self, n, off, ln):
        with open(self.files[n], 'rb') as f: f.seek(off); return f.read(ln)

def md5_of(src, n):
    h = hashlib.md5(); sz = src.size(n); o = 0
    while o < sz:
        b = src.read(n, o, 16 << 20); h.update(b); o += len(b)
    return h.hexdigest()

# ---------------------------------------------------------------- ISO writer (same layout as the dev builds)
def both16(v): return struct.pack('<H', v) + struct.pack('>H', v)
def both32(v): return struct.pack('<I', v) + struct.pack('>I', v)
def dir_record(name, lba, size, is_dir, t):
    ln = 33 + len(name); ln += ln % 2
    r = bytearray(ln); r[0] = ln; r[2:10] = both32(lba); r[10:18] = both32(size)
    r[18:25] = bytes([t.tm_year - 1900, t.tm_mon, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec, 0])
    r[25] = 2 if is_dir else 0; r[28:32] = both16(1); r[32] = len(name); r[33:33 + len(name)] = name
    return bytes(r)
def pad(s, n, fill=b' '):
    s = s.encode() if isinstance(s, str) else s
    return s[:n] + fill * (n - len(s[:n]))

def write_iso(out, sizes, writer, volid='SEVEN'):
    t = time.gmtime(978307200)
    names = sorted(sizes)
    elf = [n for n in names if n.startswith('SLPS')]
    small = [n for n in names if n.endswith(('.IRX', '.IMG'))]
    first = [n for n in ['SYSTEM.CNF'] if n in names]
    order = first + elf + small + [n for n in names if n not in first + elf + small]
    PT_L, PT_M, ROOT_LBA, ROOT_SECTORS = 257, 259, 261, 2
    lba = ROOT_LBA + ROOT_SECTORS; layout = {}
    for n in order:
        layout[n] = (lba, sizes[n]); lba += (sizes[n] + SECTOR - 1) // SECTOR
    total = lba; root_size = ROOT_SECTORS * SECTOR
    recs = [dir_record(b'\0', ROOT_LBA, root_size, True, t), dir_record(b'\1', ROOT_LBA, root_size, True, t)]
    for n in names: recs.append(dir_record((n + ';1').encode(), layout[n][0], layout[n][1], False, t))
    rootdir = bytearray()
    for r in recs:
        if len(rootdir) % SECTOR + len(r) > SECTOR: rootdir += b'\0' * (SECTOR - len(rootdir) % SECTOR)
        rootdir += r
    rootdir += b'\0' * (root_size - len(rootdir))
    ptl = bytes([1, 0]) + struct.pack('<I', ROOT_LBA) + struct.pack('<H', 1) + b'\0\0'
    ptm = bytes([1, 0]) + struct.pack('>I', ROOT_LBA) + struct.pack('>H', 1) + b'\0\0'
    pvd = bytearray(SECTOR)
    pvd[0] = 1; pvd[1:6] = b'CD001'; pvd[6] = 1; pvd[8:40] = pad('PLAYSTATION', 32); pvd[40:72] = pad(volid, 32)
    pvd[80:88] = both32(total); pvd[120:124] = both16(1); pvd[124:128] = both16(1); pvd[128:132] = both16(SECTOR)
    pvd[132:140] = both32(len(ptl)); pvd[140:144] = struct.pack('<I', PT_L); pvd[144:148] = struct.pack('<I', PT_L + 1)
    pvd[148:152] = struct.pack('>I', PT_M); pvd[152:156] = struct.pack('>I', PT_M + 1)
    pvd[156:190] = dir_record(b'\0', ROOT_LBA, root_size, True, t)
    pvd[190:318] = pad('', 128); pvd[318:446] = pad('', 128); pvd[446:574] = pad('', 128)
    pvd[574:702] = pad('PLAYSTATION', 128); pvd[702:813] = pad('', 111)
    vd = time.strftime('%Y%m%d%H%M%S', t).encode() + b'00' + b'\0'
    pvd[813:830] = vd; pvd[830:847] = vd; pvd[847:864] = b'0' * 16 + b'\0'; pvd[864:881] = b'0' * 16 + b'\0'; pvd[881] = 1
    term = bytearray(SECTOR); term[0] = 255; term[1:6] = b'CD001'; term[6] = 1
    with open(out, 'wb') as f:
        f.write(b'\0' * 16 * SECTOR); f.write(pvd); f.write(term); f.write(b'\0' * (PT_L - 18) * SECTOR)
        for p in (ptl, ptl, ptm, ptm): f.write(p + b'\0' * (SECTOR - len(p)))
        f.write(rootdir)
        for n in order:
            assert f.tell() == layout[n][0] * SECTOR
            writer(n, f)
            r = sizes[n] % SECTOR
            if r: f.write(b'\0' * (SECTOR - r))

# ---------------------------------------------------------------- patching
def main(patch, source, out):
    # the patch may be split into <name>, <name>.2, <name>.3 ... (kept in the same folder)
    data = open(patch, 'rb').read(); k = 2
    while os.path.exists(patch + '.%d' % k): data += open(patch + '.%d' % k, 'rb').read(); k += 1
    if data[:len(MAGIC)] != MAGIC: raise SystemExit('not a Molmorth patch file')
    hl, zl = struct.unpack_from('<II', data, len(MAGIC)); o = len(MAGIC) + 8
    hdr = json.loads(data[o:o + hl]); o += hl
    if len(data) < o + zl: raise SystemExit('patch file incomplete: keep %s.2 (and any further parts) next to it' % os.path.basename(patch))
    blob = zlib.decompress(data[o:o + zl])
    src = DirSource(source) if os.path.isdir(source) else IsoSource(source)
    files = hdr['files']
    print('checking the original disc...')
    for n, e in files.items():
        if n not in src.files: raise SystemExit('file missing from the source disc: ' + n)
        if src.size(n) != e['src_size'] or md5_of(src, n) != e['src_md5']:
            raise SystemExit('%s does not match the expected original (wrong version or modified dump). '
                             'This patch needs "7 (Seven) - Molmorth no Kiheitai (Japan) (v2.00)".' % n)
        print('  ok', n)
    def writer(n, f):
        e = files[n]; h = hashlib.md5()
        def put(b): f.write(b); h.update(b)
        if 'ops' not in e:
            o = 0
            while o < e['src_size']:
                b = src.read(n, o, 16 << 20); put(b); o += len(b)
        else:
            for kind, a, ln in e['ops']:
                if kind == 'a': put(blob[a:a + ln])
                else:
                    o = 0
                    while o < ln:
                        b = src.read(n, a + o, min(16 << 20, ln - o)); put(b); o += len(b)
        if h.hexdigest() != e['dst_md5']: raise SystemExit('internal error: %s came out wrong' % n)
        print('  wrote', n)
    print('building', out)
    write_iso(out, {n: e['dst_size'] for n, e in files.items()}, writer)
    print('done. Play "%s" in PCSX2 or burn it to a DVD-R.' % out)

if __name__ == '__main__':
    if len(sys.argv) != 4: print(__doc__); sys.exit(1)
    main(*sys.argv[1:4])
