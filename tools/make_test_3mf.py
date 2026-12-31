#!/usr/bin/env python3
"""Legacy entry point: generate the new two-plate Bambu project and refresh old filename."""
import shutil
from make_bambu_projects import ROOT, OUT, PROJECTS, gen
if __name__=='__main__':
    gen(*PROJECTS[0])
    shutil.copyfile(OUT/PROJECTS[0][0], ROOT/'models/P0_fit_test_P1S.3mf')
