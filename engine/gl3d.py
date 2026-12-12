"""Tiny instanced box/sphere renderer with shadows, point lights, fog and bevel edges.
Blocky plastic look. Headless via EGL (llvmpipe)."""
import numpy as np, moderngl, math

W, H = 1080, 1920

# ---------------- matrix helpers ----------------
def T(x, y, z):
    m = np.eye(4, dtype='f4'); m[:3, 3] = (x, y, z); return m
def S(x, y=None, z=None):
    if y is None: y = z = x
    return np.diag([x, y, z, 1]).astype('f4')
def Rx(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1]], 'f4')
def Ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1]], 'f4')
def Rz(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1]], 'f4')
def M(*ms):
    r = np.eye(4, dtype='f4')
    for m in ms: r = r @ m
    return r

def look_at(eye, tgt, up=(0, 1, 0)):
    eye, tgt, up = map(lambda v: np.array(v, 'f8'), (eye, tgt, up))
    f = tgt - eye; f /= np.linalg.norm(f)
    s = np.cross(f, up); s /= np.linalg.norm(s)
    u = np.cross(s, f)
    m = np.eye(4)
    m[0, :3] = s; m[1, :3] = u; m[2, :3] = -f
    m[:3, 3] = -m[:3, :3] @ eye
    return m.astype('f4')

def perspective(fov_deg, aspect, near, far):
    f = 1 / math.tan(math.radians(fov_deg) / 2)
    m = np.zeros((4, 4), 'f4')
    m[0, 0] = f / aspect; m[1, 1] = f
    m[2, 2] = (far + near) / (near - far); m[2, 3] = 2 * far * near / (near - far)
    m[3, 2] = -1
    return m

def ortho(l, r, b, t, n, f):
    m = np.eye(4, dtype='f4')
    m[0, 0] = 2/(r-l); m[1, 1] = 2/(t-b); m[2, 2] = -2/(f-n)
    m[0, 3] = -(r+l)/(r-l); m[1, 3] = -(t+b)/(t-b); m[2, 3] = -(f+n)/(f-n)
    return m

def hexc(h, a=1.0):
    h = h.lstrip('#')
    return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255)

# ---------------- meshes ----------------
def cube_mesh():
    v = []
    faces = [((1,0,0),(0,1,0),(0,0,1)), ((-1,0,0),(0,1,0),(0,0,-1)),
             ((0,1,0),(0,0,1),(1,0,0)), ((0,-1,0),(0,0,-1),(1,0,0)),
             ((0,0,1),(1,0,0),(0,1,0)), ((0,0,-1),(-1,0,0),(0,1,0))]
    for n, a, b in faces:
        n, a, b = map(np.array, (n, a, b))
        c = n * 0.5
        quad = [c - a*.5 - b*.5, c + a*.5 - b*.5, c + a*.5 + b*.5, c - a*.5 + b*.5]
        # ensure CCW from outside
        if np.dot(np.cross(quad[1]-quad[0], quad[2]-quad[0]), n) < 0: quad = quad[::-1]
        for i in (0, 1, 2, 0, 2, 3):
            v.append([*quad[i], *n])
    return np.array(v, 'f4')

def sphere_mesh(seg=24, ring=16):
    v = []
    def p(i, j):
        th = math.pi * j / ring; ph = 2 * math.pi * i / seg
        x = math.sin(th) * math.cos(ph); y = math.cos(th); z = math.sin(th) * math.sin(ph)
        return [x*.5, y*.5, z*.5, x, y, z]
    for j in range(ring):
        for i in range(seg):
            a, b, c, d = p(i, j), p(i+1, j), p(i+1, j+1), p(i, j+1)
            v += [a, c, b, a, d, c]
    return np.array(v, 'f4')

def cyl_mesh(seg=24):
    v = []
    for i in range(seg):
        a0 = 2*math.pi*i/seg; a1 = 2*math.pi*(i+1)/seg
        x0, z0, x1, z1 = math.cos(a0)*.5, math.sin(a0)*.5, math.cos(a1)*.5, math.sin(a1)*.5
        n0 = [math.cos(a0), 0, math.sin(a0)]; n1 = [math.cos(a1), 0, math.sin(a1)]
        v += [[x0,-.5,z0,*n0],[x1,.5,z1,*n1],[x1,-.5,z1,*n1],[x0,-.5,z0,*n0],[x0,.5,z0,*n0],[x1,.5,z1,*n1]]
        v += [[0,.5,0,0,1,0],[x0,.5,z0,0,1,0],[x1,.5,z1,0,1,0]]
        v += [[0,-.5,0,0,-1,0],[x1,-.5,z1,0,-1,0],[x0,-.5,z0,0,-1,0]]
    return np.array(v, 'f4')

def fix_winding(m):
    v = m.reshape(-1, 3, 6).copy()
    for tri in v:
        p = tri[:, :3]; n = np.cross(p[1] - p[0], p[2] - p[0])
        if np.dot(n, tri[:, 3:].mean(0)) < 0:
            tri[[1, 2]] = tri[[2, 1]]
    return v.reshape(-1, 6)

VS = """
#version 330
in vec3 in_pos; in vec3 in_nrm;
in mat4 i_model; in vec4 i_col; in float i_bevel;
uniform mat4 u_vp; uniform mat4 u_lvp;
out vec3 v_wpos; out vec3 v_nrm; out vec4 v_col; out vec3 v_lpos; out vec4 v_lclip; out vec3 v_scale; out float v_bevel;
void main(){
  vec4 wp = i_model * vec4(in_pos,1.0);
  v_wpos = wp.xyz;
  mat3 nm = transpose(inverse(mat3(i_model)));
  v_nrm = normalize(nm * in_nrm);
  v_col = i_col; v_lpos = in_pos; v_bevel = i_bevel;
  v_scale = vec3(length(i_model[0].xyz), length(i_model[1].xyz), length(i_model[2].xyz));
  v_lclip = u_lvp * wp;
  gl_Position = u_vp * wp;
}"""
FS = """
#version 330
in vec3 v_wpos; in vec3 v_nrm; in vec4 v_col; in vec3 v_lpos; in vec4 v_lclip; in vec3 v_scale; in float v_bevel;
uniform sampler2DShadow u_shadow;
uniform vec3 u_sun_dir; uniform vec3 u_sun_col; uniform vec3 u_sky; uniform vec3 u_gnd;
uniform vec3 u_fog; uniform float u_fog_d; uniform vec3 u_eye;
uniform int u_nl; uniform vec3 u_lp[12]; uniform vec3 u_lc[12]; uniform float u_lr[12];
uniform float u_shadow_on;
out vec4 f;
void main(){
  vec3 n = normalize(v_nrm);
  vec3 base = v_col.rgb;
  // bevel edge darkening (box only)
  if (v_bevel > 0.0) {
    vec3 a = abs(v_lpos) * 2.0; // 0..1 toward faces
    vec3 an = abs(n);
    vec3 d = (1.0 - a) * v_scale * 0.5; // world distance to each face
    float e = 1e5;
    // distance to edges on this face: the two axes not aligned with the normal-ish
    vec3 m = step(an, vec3(0.6));
    if (m.x > 0.5) e = min(e, d.x);
    if (m.y > 0.5) e = min(e, d.y);
    if (m.z > 0.5) e = min(e, d.z);
    float bw = v_bevel;
    float k = smoothstep(0.0, bw, e);
    base *= mix(0.72, 1.0, k);
    base += (1.0-k)*0.06*(n.y>0.5?1.0:0.0);
  }
  float emis = v_col.a;
  // shadow
  vec3 lc = v_lclip.xyz / v_lclip.w * 0.5 + 0.5;
  float sh = 1.0;
  if (u_shadow_on > 0.5 && lc.x>0.0 && lc.x<1.0 && lc.y>0.0 && lc.y<1.0 && lc.z<1.0) {
    float s = 0.0; float tx = 1.0/2048.0;
    for (int i=-1;i<=1;i++) for (int j=-1;j<=1;j++)
      s += texture(u_shadow, vec3(lc.xy + vec2(i,j)*tx*1.5, lc.z - 0.0015));
    sh = s/9.0;
  }
  float ndl = max(dot(n, -u_sun_dir), 0.0);
  vec3 amb = mix(u_gnd, u_sky, n.y*0.5+0.5);
  vec3 col = base * (amb + u_sun_col * ndl * mix(0.35, 1.0, sh));
  vec3 V = normalize(u_eye - v_wpos);
  vec3 Hh = normalize(V - u_sun_dir);
  col += u_sun_col * pow(max(dot(n,Hh),0.0), 40.0) * 0.18 * sh;
  for (int i=0;i<u_nl;i++){
    vec3 L = u_lp[i] - v_wpos; float dd = length(L); L/=dd;
    float att = clamp(1.0 - dd/u_lr[i], 0.0, 1.0); att*=att;
    col += base * u_lc[i] * max(dot(n,L),0.0) * att;
    col += u_lc[i] * pow(max(dot(n, normalize(V+L)),0.0), 30.0) * 0.25 * att;
  }
  // rim
  col += amb * pow(1.0 - max(dot(n,V),0.0), 3.0) * 0.25;
  col = mix(col, base*1.25, emis);
  float dist = length(u_eye - v_wpos);
  float fg = 1.0 - exp(-pow(dist*u_fog_d, 1.6));
  col = mix(col, u_fog, clamp(fg,0.0,1.0));
  f = vec4(col, 1.0);
}"""
SVS = """
#version 330
in vec3 in_pos; in mat4 i_model;
uniform mat4 u_lvp;
void main(){ gl_Position = u_lvp * i_model * vec4(in_pos,1.0); }"""
SFS = """#version 330
void main(){}"""
BGVS = """#version 330
in vec2 p; out vec2 uv; void main(){ uv=p*0.5+0.5; gl_Position=vec4(p,0.999,1.0);}"""
BGFS = """#version 330
in vec2 uv; uniform vec3 top; uniform vec3 bot; out vec4 f;
void main(){ f=vec4(mix(bot,top,smoothstep(0.2,1.0,uv.y)),1.0);}"""


class Renderer:
    def __init__(self, w=W, h=H, samples=4):
        self.w, self.h = w, h
        self.ctx = moderngl.create_standalone_context(backend='egl')
        ctx = self.ctx
        self.prog = ctx.program(vertex_shader=VS, fragment_shader=FS)
        self.sprog = ctx.program(vertex_shader=SVS, fragment_shader=SFS)
        self.bg = ctx.program(vertex_shader=BGVS, fragment_shader=BGFS)
        self.bgvao = ctx.vertex_array(self.bg, [(ctx.buffer(np.array([-1,-1,1,-1,1,1,-1,-1,1,1,-1,1],'f4')), '2f', 'p')])
        self.meshes = {}
        for name, data in (('box', cube_mesh()), ('ball', fix_winding(sphere_mesh())), ('cyl', fix_winding(cyl_mesh()))):
            vbo = ctx.buffer(data)
            ibo = ctx.buffer(reserve=4 * 21 * 4096, dynamic=True)
            vao = ctx.vertex_array(self.prog, [(vbo, '3f 3f', 'in_pos', 'in_nrm'),
                                               (ibo, '16f 4f 1f/i', 'i_model', 'i_col', 'i_bevel')])
            svao = ctx.vertex_array(self.sprog, [(vbo, '3f 12x', 'in_pos'),
                                                 (ibo, '16f 20x/i', 'i_model')])
            self.meshes[name] = (vbo, ibo, vao, svao, len(data))
        self.msfbo = ctx.framebuffer(color_attachments=[ctx.renderbuffer((w, h), 4, samples=samples)],
                                     depth_attachment=ctx.depth_renderbuffer((w, h), samples=samples))
        self.fbo = ctx.framebuffer(color_attachments=[ctx.renderbuffer((w, h), 4)])
        self.shtex = ctx.depth_texture((2048, 2048))
        self.shtex.compare_func = '<='
        self.shtex.filter = (moderngl.LINEAR, moderngl.LINEAR)
        self.shfbo = ctx.framebuffer(depth_attachment=self.shtex)

    def render(self, items, cam, env):
        """items: list of (shape, mat4, rgb, emissive, bevel)
        cam: dict(eye, target, fov)
        env: dict sky_top, sky_bot, sun_dir, sun_col, amb_sky, amb_gnd, fog, fog_d, lights[(pos,col,radius)], shadow_center, shadow_size"""
        ctx = self.ctx
        groups = {'box': [], 'ball': [], 'cyl': []}
        for it in items:
            shape, m, c = it[0], it[1], it[2]
            e = it[3] if len(it) > 3 else 0.0
            b = it[4] if len(it) > 4 else (0.12 if shape == 'box' else 0.0)
            groups[shape].append(np.concatenate([m.T.reshape(-1), [c[0], c[1], c[2], e, b]]).astype('f4'))
        sun = np.array(env.get('sun_dir', (-0.4, -1, -0.5)), 'f4'); sun /= np.linalg.norm(sun)
        sc = np.array(env.get('shadow_center', cam['target']), 'f4')
        ss = env.get('shadow_size', 30)
        lview = look_at(sc - sun * 80, sc, (0, 1, 0) if abs(sun[1]) < .99 else (1, 0, 0))
        lvp = ortho(-ss, ss, -ss, ss, 1, 200) @ lview
        for k, rows in groups.items():
            if rows:
                arr = np.stack(rows)
                self.meshes[k][1].orphan(arr.nbytes); self.meshes[k][1].write(arr.tobytes())
        ctx.enable(moderngl.DEPTH_TEST | moderngl.CULL_FACE)
        # shadow pass
        shadow_on = env.get('shadow', True)
        self.shfbo.use(); self.shfbo.clear(depth=1.0)
        if shadow_on:
            self.sprog['u_lvp'].write(lvp.T.tobytes())
            ctx.disable(moderngl.CULL_FACE)
            for k, rows in groups.items():
                if rows: self.meshes[k][3].render(vertices=self.meshes[k][4], instances=len(rows))
            ctx.enable(moderngl.CULL_FACE)
        # main
        self.msfbo.use(); self.msfbo.clear(0, 0, 0, 1, depth=1.0)
        ctx.disable(moderngl.DEPTH_TEST)
        self.bg['top'].value = tuple(env.get('sky_top', (0.4, 0.6, 0.95)))
        self.bg['bot'].value = tuple(env.get('sky_bot', (0.8, 0.9, 1.0)))
        self.bgvao.render()
        ctx.enable(moderngl.DEPTH_TEST)
        view = look_at(cam['eye'], cam['target'], cam.get('up', (0, 1, 0)))
        proj = perspective(cam.get('fov', 50), self.w / self.h, 0.1, 600)
        p = self.prog
        p['u_vp'].write((proj @ view).T.tobytes())
        p['u_lvp'].write(lvp.T.tobytes())
        p['u_sun_dir'].value = tuple(sun)
        p['u_sun_col'].value = tuple(env.get('sun_col', (1.0, 0.95, 0.85)))
        p['u_sky'].value = tuple(env.get('amb_sky', (0.45, 0.5, 0.6)))
        p['u_gnd'].value = tuple(env.get('amb_gnd', (0.25, 0.22, 0.2)))
        p['u_fog'].value = tuple(env.get('fog', env.get('sky_bot', (0.8, 0.9, 1.0))))
        p['u_fog_d'].value = env.get('fog_d', 0.008)
        p['u_eye'].value = tuple(map(float, cam['eye']))
        p['u_shadow_on'].value = 1.0 if shadow_on else 0.0
        lights = env.get('lights', [])[:12]
        p['u_nl'].value = len(lights)
        if lights:
            lp = np.zeros((12, 3), 'f4'); lc = np.zeros((12, 3), 'f4'); lr = np.ones(12, 'f4')
            for i, (pos, col, rad) in enumerate(lights):
                lp[i] = pos; lc[i] = col; lr[i] = rad
            p['u_lp'].write(lp.tobytes()); p['u_lc'].write(lc.tobytes()); p['u_lr'].write(lr.tobytes())
        self.shtex.use(0); p['u_shadow'].value = 0
        for k, rows in groups.items():
            if rows: self.meshes[k][2].render(vertices=self.meshes[k][4], instances=len(rows))
        ctx.copy_framebuffer(self.fbo, self.msfbo)
        data = self.fbo.read(components=3)
        img = np.frombuffer(data, 'u1').reshape(self.h, self.w, 3)[::-1]
        return img
