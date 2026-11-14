import sys; sys.argv=['mc_sep.py','n=0']; __file__='/tmp/claude-0/-home-claude-enceladus-project/387a63e6-74bb-5ad4-9017-f0e439f6e9e6/scratchpad/cycle1/reviewer/mc_sep.py'
exec(open(__file__).read().split("if __name__")[0])
nom=nominal()
for k in [28,32,34,36,37,38,39,40]:
  x=nom['X'][k]; rel=model.C@x[:3]; uh=model.r_site/np.linalg.norm(model.r_site)
  v=uh@rel; hz=np.linalg.norm(rel-v*uh); print(k,'t',round(nom['t'][k]-nom['t'][0]),'h_m',round(hgt(x)*L*1000,1),'vert_m',round(v*L*1000,1),'horiz_m',round(hz*L*1000,1),'v_ms',round(np.linalg.norm(x[3:6])*L*1000,2))
