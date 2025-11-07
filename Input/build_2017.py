import ROOT
from ROOT import *
import os
from array import array
import math
from math import *
import sys
import glob
import csv
import ctypes
from ctypes import *
import XRootD
from pyxrootd import client
import numpy as np

from buildfile_2017 import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	#Signal Files
	sfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/NanoTool_UL_ParticleNet/M10_UL_nano_2017_merged.root"
	sfile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/NanoTool_UL_ParticleNet/M20_UL_nano_2017_merged.root"
	sfile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/NanoTool_UL_ParticleNet/M25_UL_nano_2017_merged.root"
	sfile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/NanoTool_UL_ParticleNet/M50_UL_nano_2017_merged.root"
	sfile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/NanoTool_UL_ParticleNet/M75_UL_nano_2017_merged.root"
	sfile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/NanoTool_UL_ParticleNet/M100_UL_nano_2017_merged.root"
	sfile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/NanoTool_UL_ParticleNet/M125_UL_nano_2017_merged.root"
	sfile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2017/NanoTool_UL_ParticleNet/M150_UL_nano_2017_merged.root"

	name = "SigFile_2017"
	RData = Build(name, sfile1, sfile2, sfile3, sfile4, sfile5, sfile6, sfile7, sfile8)
	print("SigFile_2017 Finished")
