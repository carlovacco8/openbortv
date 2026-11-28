import struct, hashlib, zlib, sys

NO_INDEX = 0xffffffff

def uleb(v):
    out = b''
    while True:
        b = v & 0x7f; v >>= 7
        if v: out += bytes([b | 0x80])
        else: return out + bytes([b])

def sleb(v):
    out = b''
    while True:
        b = v & 0x7f; v >>= 7
        if (v == 0 and not b & 0x40) or (v == -1 and b & 0x40):
            return out + bytes([b])
        out += bytes([b | 0x80])

def shorty(t):
    return 'L' if t[0] in 'L[' else t

class Method:
    def __init__(self, cls, name, ret, params):
        self.cls, self.name, self.ret, self.params = cls, name, ret, tuple(params)
    def key(self): return (self.cls, self.name, self.ret, self.params)

class Field:
    def __init__(self, cls, name, typ): self.cls, self.name, self.typ = cls, name, typ
    def key(self): return (self.cls, self.name, self.typ)

# ---------------- assembler ----------------
class Code:
    def __init__(self, regs, ins):
        self.regs, self.ins = regs, ins
        self.items = []   # (kind, data)
        self.labels = {}
        self.tries = []   # (start_label, end_label, handler_label)
        self.outs = 0
    def L(self, name): self.items.append(('label', name))
    def raw(self, units, ref=None, branch=None):
        self.items.append(('ins', (units, ref, branch)))
    # helpers
    def op10x(self, op): self.raw([op])
    def op11x(self, op, a): self.raw([op | a << 8])
    def op12x(self, op, a, b): self.raw([op | ((b << 4 | a) << 8)])
    def const4(self, a, v): assert -8 <= v < 8 and a < 16; self.raw([0x12 | (((v & 0xf) << 4 | a) << 8)])
    def const16(self, a, v): self.raw([0x13 | a << 8, v & 0xffff])
    def const32(self, a, v): self.raw([0x14 | a << 8, v & 0xffff, (v >> 16) & 0xffff])
    def op21c(self, op, a, ref): self.raw([op | a << 8, 0], ref=ref)
    def const_string(self, a, s): self.op21c(0x1a, a, ('s', s))
    def const_class(self, a, t): self.op21c(0x1c, a, ('t', t))
    def new_instance(self, a, t): self.op21c(0x22, a, ('t', t))
    def op22c(self, op, a, b, ref): assert a < 16 and b < 16; self.raw([op | (b << 4 | a) << 8, 0], ref=ref)
    def new_array(self, a, size, t): self.op22c(0x23, a, size, ('t', t))
    def iget(self, a, obj, f): self.op22c(0x52, a, obj, ('f', f))
    def iget_object(self, a, obj, f): self.op22c(0x54, a, obj, ('f', f))
    def iput(self, a, obj, f): self.op22c(0x59, a, obj, ('f', f))
    def iput_object(self, a, obj, f): self.op22c(0x5b, a, obj, ('f', f))
    def aput_object(self, a, arr, idx): self.raw([0x4d | a << 8, arr | idx << 8])
    def aget_object(self, a, arr, idx): self.raw([0x46 | a << 8, arr | idx << 8])
    def add_lit8(self, a, b, v): self.raw([0xd8 | a << 8, b | (v & 0xff) << 8])
    def invoke(self, kind, regs, m):
        op = {'virtual': 0x6e, 'super': 0x6f, 'direct': 0x70, 'static': 0x71, 'interface': 0x72}[kind]
        assert len(regs) <= 5 and all(r < 16 for r in regs)
        r = list(regs) + [0] * (5 - len(regs))
        self.outs = max(self.outs, len(regs))
        self.raw([op | len(regs) << 12 | r[4] << 8, 0, r[0] | r[1] << 4 | r[2] << 8 | r[3] << 12], ref=('m', m))
    def invoke_range(self, kind, first, count, m):
        op = {'virtual': 0x74, 'direct': 0x76, 'static': 0x77, 'interface': 0x78}[kind]
        self.outs = max(self.outs, count)
        self.raw([op | count << 8, 0, first], ref=('m', m))
    def move_result(self, a): self.op11x(0x0a, a)
    def move_result_object(self, a): self.op11x(0x0c, a)
    def move_exception(self, a): self.op11x(0x0d, a)
    def move_object(self, a, b): self.op12x(0x07, a, b)
    def array_length(self, a, b): self.op12x(0x21, a, b)
    def return_void(self): self.op10x(0x0e)
    def return_object(self, a): self.op11x(0x11, a)
    def goto(self, lbl): self.raw([0x29, 0], branch=(lbl, 1, 'u16'))
    def if_z(self, kind, a, lbl):
        op = {'eqz': 0x38, 'nez': 0x39, 'ltz': 0x3a, 'gez': 0x3b, 'gtz': 0x3c, 'lez': 0x3d}[kind]
        self.raw([op | a << 8, 0], branch=(lbl, 1, 'u16'))
    def if_2(self, kind, a, b, lbl):
        op = {'eq': 0x32, 'ne': 0x33, 'lt': 0x34, 'ge': 0x35, 'gt': 0x36, 'le': 0x37}[kind]
        self.raw([op | (b << 4 | a) << 8, 0], branch=(lbl, 1, 'u16'))
    def try_catch_all(self, start, end, handler): self.tries.append((start, end, handler))

    def assemble(self, resolve):
        pc = 0; addr = {}
        for k, d in self.items:
            if k == 'label': self.labels[d] = pc
            else: addr[id(d)] = pc; pc += len(d[0])
        units = []
        for k, d in self.items:
            if k == 'label': continue
            u, ref, br = d
            u = list(u)
            if ref:
                idx = resolve(ref)
                assert idx < 0x10000
                u[1] = idx
            if br:
                lbl, pos, _ = br
                off = self.labels[lbl] - addr[id(d)]
                u[pos] = off & 0xffff
            units += u
        return units

# ---------------- dex writer ----------------
class Dex:
    def __init__(self):
        self.strings = set(); self.types = set(); self.protos = set()
        self.fields = {}; self.methods = {}
        self.classes = []
    def addtype(self, t): self.types.add(t); self.strings.add(t)
    def addproto(self, ret, params):
        self.addtype(ret); [self.addtype(p) for p in params]
        sh = shorty(ret) + ''.join(shorty(p) for p in params)
        self.strings.add(sh); self.protos.add((sh, ret, tuple(params)))
    def addmethod(self, m):
        self.addtype(m.cls); self.strings.add(m.name); self.addproto(m.ret, m.params)
        self.methods[m.key()] = m
    def addfield(self, f):
        self.addtype(f.cls); self.addtype(f.typ); self.strings.add(f.name); self.fields[f.key()] = f
    def addclass(self, name, sup, ifaces, fields, direct, virtual):
        self.addtype(name); self.addtype(sup); [self.addtype(i) for i in ifaces]
        for f, _ in fields: self.addfield(f)
        for m, _, code in direct + virtual:
            self.addmethod(m)
            for k, d in code.items:
                if k == 'ins' and d[1]:
                    kind, v = d[1]
                    if kind == 's': self.strings.add(v)
                    elif kind == 't': self.addtype(v)
                    elif kind == 'f': self.addfield(v)
                    elif kind == 'm': self.addmethod(v)
        self.classes.append((name, sup, ifaces, fields, direct, virtual))

    def build(self):
        u16key = lambda s: s.encode('utf-16-be')
        strings = sorted(self.strings, key=u16key)
        sidx = {s: i for i, s in enumerate(strings)}
        types = sorted(self.types, key=lambda t: sidx[t])
        tidx = {t: i for i, t in enumerate(types)}
        protos = sorted(self.protos, key=lambda p: (tidx[p[1]], [tidx[x] for x in p[2]]))
        pidx = {(p[1], p[2]): i for i, p in enumerate(protos)}
        fields = sorted(self.fields, key=lambda k: (tidx[k[0]], sidx[k[1]], tidx[k[2]]))
        fidx = {k: i for i, k in enumerate(fields)}
        methods = sorted(self.methods, key=lambda k: (tidx[k[0]], sidx[k[1]], pidx[(k[2], k[3])]))
        midx = {k: i for i, k in enumerate(methods)}

        def resolve(ref):
            kind, v = ref
            return {'s': lambda: sidx[v], 't': lambda: tidx[v], 'f': lambda: fidx[v.key()], 'm': lambda: midx[v.key()]}[kind]()

        n_s, n_t, n_p, n_f, n_m, n_c = len(strings), len(types), len(protos), len(fields), len(methods), len(self.classes)
        off = 0x70
        s_off = off; off += 4 * n_s
        t_off = off; off += 4 * n_t
        p_off = off; off += 12 * n_p
        f_off = off; off += 8 * n_f
        m_off = off; off += 8 * n_m
        c_off = off; off += 32 * n_c
        data_off = off
        data = bytearray()
        def cur(): return data_off + len(data)
        def align4():
            while cur() % 4: data.append(0)
        # type lists
        tl_offs = {}
        lists = set(p[2] for p in protos if p[2]) | set(tuple(c[2]) for c in self.classes if c[2])
        tl_start = None
        for lst in sorted(lists, key=lambda l: [tidx[x] for x in l]):
            align4()
            if tl_start is None: tl_start = cur()
            tl_offs[lst] = cur()
            data += struct.pack('<I', len(lst)) + b''.join(struct.pack('<H', tidx[x]) for x in lst)
        # code items
        align4(); code_start = cur(); code_offs = {}; ncode = 0
        for c in self.classes:
            for m, acc, code in c[4] + c[5]:
                align4()
                code_offs[m.key()] = cur(); ncode += 1
                units = code.assemble(resolve)
                data += struct.pack('<HHHHII', code.regs, code.ins, code.outs, len(code.tries), 0, len(units))
                data += b''.join(struct.pack('<H', u) for u in units)
                if code.tries:
                    if len(units) % 2: data += b'\0\0'
                    handlers = b''; hoffs = []
                    hdr = uleb(len(code.tries))
                    # compute handler offsets
                    entries = []
                    for (s, e, h) in code.tries:
                        entries.append(sleb(0) + uleb(code.labels[h]))
                    pos = len(hdr)
                    for e in entries: hoffs.append(pos); pos += len(e)
                    for (s, e, h), ho in zip(code.tries, hoffs):
                        st = code.labels[s]; en = code.labels[e]
                        data += struct.pack('<IHH', st, en - st, ho)
                    data += hdr + b''.join(entries)
        # string data
        sd_start = cur(); sd_offs = []
        for s in strings:
            sd_offs.append(cur())
            data += uleb(len(s.encode('utf-16-le')) // 2) + s.encode('utf8') + b'\0'
        # class data
        cd_start = cur(); cd_offs = []
        for name, sup, ifaces, flds, direct, virtual in self.classes:
            cd_offs.append(cur())
            inst = sorted(flds, key=lambda f: fidx[f[0].key()])
            dm = sorted(direct, key=lambda m: midx[m[0].key()])
            vm = sorted(virtual, key=lambda m: midx[m[0].key()])
            data += uleb(0) + uleb(len(inst)) + uleb(len(dm)) + uleb(len(vm))
            prev = 0
            for f, acc in inst:
                i = fidx[f.key()]; data += uleb(i - prev) + uleb(acc); prev = i
            for grp in (dm, vm):
                prev = 0
                for m, acc, code in grp:
                    i = midx[m.key()]; data += uleb(i - prev) + uleb(acc) + uleb(code_offs[m.key()]); prev = i
        align4(); map_off = cur()
        mp = [(0, 1, 0), (1, n_s, s_off), (2, n_t, t_off), (3, n_p, p_off)]
        if n_f: mp.append((4, n_f, f_off))
        mp += [(5, n_m, m_off), (6, n_c, c_off)]
        if lists: mp.append((0x1001, len(lists), tl_start))
        mp += [(0x2001, ncode, code_start), (0x2002, n_s, sd_start), (0x2000, n_c, cd_start), (0x1000, 1, map_off)]
        mp.sort(key=lambda x: x[2])
        data += struct.pack('<I', len(mp)) + b''.join(struct.pack('<HHII', t, 0, n, o) for t, n, o in mp)
        total = data_off + len(data)
        out = bytearray(total)
        out[data_off:] = data
        struct.pack_into('<8sI20sIIIIIIIIIIIIIIIIIIII', out, 0, b'dex\n035\0', 0, b'\0' * 20,
                         total, 0x70, 0x12345678, 0, 0, map_off,
                         n_s, s_off, n_t, t_off, n_p, p_off, n_f, f_off if n_f else 0, n_m, m_off, n_c, c_off,
                         len(data), data_off)
        for i, o in enumerate(sd_offs): struct.pack_into('<I', out, s_off + 4 * i, o)
        for i, t in enumerate(types): struct.pack_into('<I', out, t_off + 4 * i, sidx[t])
        for i, (sh, ret, params) in enumerate(protos):
            struct.pack_into('<III', out, p_off + 12 * i, sidx[sh], tidx[ret], tl_offs[params] if params else 0)
        for i, k in enumerate(fields):
            struct.pack_into('<HHI', out, f_off + 8 * i, tidx[k[0]], tidx[k[2]], sidx[k[1]])
        for i, k in enumerate(methods):
            struct.pack_into('<HHI', out, m_off + 8 * i, tidx[k[0]], pidx[(k[2], k[3])], sidx[k[1]])
        for i, (name, sup, ifaces, *_r) in enumerate(self.classes):
            struct.pack_into('<IIIIIIII', out, c_off + 32 * i, tidx[name], 1, tidx[sup],
                             tl_offs[tuple(ifaces)] if ifaces else 0, NO_INDEX, 0, cd_offs[i], 0)
        out[12:32] = hashlib.sha1(bytes(out[32:])).digest()
        struct.pack_into('<I', out, 8, zlib.adler32(bytes(out[12:])))
        return bytes(out)
