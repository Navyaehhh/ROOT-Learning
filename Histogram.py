import ROOT
import numpy as np
 
c = ROOT.TCanvas()
h = ROOT.TH1D("h1", "h1", 100, -5, 5)
h.FillRandom("gaus", 10000)
h.Draw("")
 
c.Draw(block=True)

# Create and initialize a test histogram to fit
myTH1D = ROOT.TH1D("th1d", "Histogram for fitting", 200, 0, 10)
myTH1D.FillRandom("gaus", 1000)
 
# Fit to a ROOT pre-defined Gaussian function "gaus"
myTH1D.Fit("gaus")