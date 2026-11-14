import sys; sys.argv=['mc_sep.py','n=0']; __file__='/tmp/claude-0/-home-claude-enceladus-project/387a63e6-74bb-5ad4-9017-f0e439f6e9e6/scratchpad/cycle1/reviewer/mc_sep.py'
exec(open(__file__).read().split("if __name__")[0])
nom=nominal()
print([(k, round(hgt(nom['X'][k])*1000,2)) for k in range(0,41,2)])  # altitude en km (hgt en unites du modele -> verifier)
