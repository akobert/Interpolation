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

from buildfile_2016 import *

#from future import division

if __name__ == "__main__":
	print("Starting Run")
	#Signal Files
	sfile1 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/NanoTool_UL_ParticleNet/M10_UL_nano_2016_merged.root"
	sfile2 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/NanoTool_UL_ParticleNet/M20_UL_nano_2016_merged.root"
	sfile3 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/NanoTool_UL_ParticleNet/M25_UL_nano_2016_merged.root"
	sfile4 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/NanoTool_UL_ParticleNet/M50_UL_nano_2016_merged.root"
	sfile5 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/NanoTool_UL_ParticleNet/M75_UL_nano_2016_merged.root"
	sfile6 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/NanoTool_UL_ParticleNet/M100_UL_nano_2016_merged.root"
	sfile7 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/NanoTool_UL_ParticleNet/M125_UL_nano_2016_merged.root"
	sfile8 = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016/NanoTool_UL_ParticleNet/M150_UL_nano_2016_merged.root"

	sfile1_APV = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/NanoTool_UL_ParticleNet/M10_UL_nano_2016_merged.root"
	sfile2_APV = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/NanoTool_UL_ParticleNet/M20_UL_nano_2016_merged.root"
	sfile3_APV = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/NanoTool_UL_ParticleNet/M25_UL_nano_2016_merged.root"
	sfile4_APV = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/NanoTool_UL_ParticleNet/M50_UL_nano_2016_merged.root"
	sfile5_APV = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/NanoTool_UL_ParticleNet/M75_UL_nano_2016_merged.root"
	sfile6_APV = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/NanoTool_UL_ParticleNet/M100_UL_nano_2016_merged.root"
	sfile7_APV = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/NanoTool_UL_ParticleNet/M125_UL_nano_2016_merged.root"
	sfile8_APV = "/home/akobert/CMSSW_11_1_0_pre7/src/RData/2016APV/NanoTool_UL_ParticleNet/M150_UL_nano_2016_merged.root"
	
	name = "SigFile_2016"
	RData = Build(name, sfile1, sfile2, sfile3, sfile4, sfile5, sfile6, sfile7, sfile8, sfile1_APV, sfile2_APV, sfile3_APV, sfile4_APV, sfile5_APV, sfile6_APV, sfile7_APV, sfile8_APV)
	print("SigFile_2016 Finished")
