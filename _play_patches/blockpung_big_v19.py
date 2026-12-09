p='play/blockpung/index.html'; s=open(p,encoding='utf-8').read()
assert 'BIG_V19' not in s
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("(W - 28 - s.left - s.right) * 0.8, avail / 1.42 * 0.85, 380)); /*INVITE_V5 판 축소*/","(W - 28 - s.left - s.right) * 0.96, avail / 1.42 * 0.92, 420)); /*BIG_V19 판 키움*/")
rep("const r = s * 0.22; /* STITCH_V4","const r = s * 0.08; /* BIG_V19 뾰족하게 */ /* STITCH_V4")
rep("rr(c, cellX(col) + 1, cellY(r) + 1, s - 2, s - 2, s * 0.2); c.fill(); } // STITCH_V4","rr(c, cellX(col) + 1, cellY(r) + 1, s - 2, s - 2, s * 0.08); c.fill(); } // STITCH_V4")
rep("rr(c, cellX(st.c + cc) + 3, cellY(st.r + r) + 3, s - 6, s - 6, s * 0.25)","rr(c, cellX(st.c + cc) + 3, cellY(st.r + r) + 3, s - 6, s - 6, s * 0.1)")
rep("c.fillStyle = '#1a1326'; rr(c, -s / 2, -s / 2, s, s, s * 0.26); c.fill(); }","c.fillStyle = '#1a1326'; rr(c, -s / 2, -s / 2, s, s, s * 0.1); c.fill(); }")
open(p,'w',encoding='utf-8').write(s)
