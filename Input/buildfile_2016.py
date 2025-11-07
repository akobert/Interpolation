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

#from future import division

class Build:
	def __init__(self, name, sfile1, sfile2, sfile3, sfile4, sfile5, sfile6, sfile7, sfile8, sfile1_APV, sfile2_APV, sfile3_APV, sfile4_APV, sfile5_APV, sfile6_APV, sfile7_APV, sfile8_APV):
		gROOT.SetBatch(True)

		#Output Files
	        ofile = ROOT.TFile(name + ".root", "RECREATE")
	        ofile.cd()

		self.s1 = TFile(sfile1, "READ")
		self.Sig10_p7_w = self.s1.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig10_f7_w = self.s1.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig10_p1 = self.s1.Get("pass_soft")	
		self.Sig10_f1 = self.s1.Get("fail_soft")	
		
		self.Sig10_p7_w_puUp = self.s1.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig10_f7_w_puUp = self.s1.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig10_p1_puUp = self.s1.Get("pass_soft_puUp")	
		self.Sig10_f1_puUp = self.s1.Get("fail_soft_puUp")	
		
		self.Sig10_p7_w_puDown = self.s1.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig10_f7_w_puDown = self.s1.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig10_p1_puDown = self.s1.Get("pass_soft_puDown")	
		self.Sig10_f1_puDown = self.s1.Get("fail_soft_puDown")	
		
		self.Sig10_p7_w_jerUp = self.s1.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig10_f7_w_jerUp = self.s1.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig10_p1_jerUp = self.s1.Get("pass_soft_jerUp")	
		self.Sig10_f1_jerUp = self.s1.Get("fail_soft_jerUp")	
		
		self.Sig10_p7_w_jerDown = self.s1.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig10_f7_w_jerDown = self.s1.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig10_p1_jerDown = self.s1.Get("pass_soft_jerDown")	
		self.Sig10_f1_jerDown = self.s1.Get("fail_soft_jerDown")	
		
		self.Sig10_p7_w_jesUp = self.s1.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig10_f7_w_jesUp = self.s1.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig10_p1_jesUp = self.s1.Get("pass_soft_jesUp")	
		self.Sig10_f1_jesUp = self.s1.Get("fail_soft_jesUp")	
		
		self.Sig10_p7_w_jesDown = self.s1.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig10_f7_w_jesDown = self.s1.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig10_p1_jesDown = self.s1.Get("pass_soft_jesDown")	
		self.Sig10_f1_jesDown = self.s1.Get("fail_soft_jesDown")	


		self.s2 = TFile(sfile2, "READ")
		self.Sig20_p7_w = self.s2.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig20_f7_w = self.s2.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig20_p1 = self.s2.Get("pass_soft")	
		self.Sig20_f1 = self.s2.Get("fail_soft")	
		
		self.Sig20_p7_w_puUp = self.s2.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig20_f7_w_puUp = self.s2.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig20_p1_puUp = self.s2.Get("pass_soft_puUp")	
		self.Sig20_f1_puUp = self.s2.Get("fail_soft_puUp")	
		
		self.Sig20_p7_w_puDown = self.s2.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig20_f7_w_puDown = self.s2.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig20_p1_puDown = self.s2.Get("pass_soft_puDown")	
		self.Sig20_f1_puDown = self.s2.Get("fail_soft_puDown")	
		
		self.Sig20_p7_w_jerUp = self.s2.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig20_f7_w_jerUp = self.s2.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig20_p1_jerUp = self.s2.Get("pass_soft_jerUp")	
		self.Sig20_f1_jerUp = self.s2.Get("fail_soft_jerUp")	
		
		self.Sig20_p7_w_jerDown = self.s2.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig20_f7_w_jerDown = self.s2.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig20_p1_jerDown = self.s2.Get("pass_soft_jerDown")	
		self.Sig20_f1_jerDown = self.s2.Get("fail_soft_jerDown")	
		
		self.Sig20_p7_w_jesUp = self.s2.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig20_f7_w_jesUp = self.s2.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig20_p1_jesUp = self.s2.Get("pass_soft_jesUp")	
		self.Sig20_f1_jesUp = self.s2.Get("fail_soft_jesUp")	
		
		self.Sig20_p7_w_jesDown = self.s2.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig20_f7_w_jesDown = self.s2.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig20_p1_jesDown = self.s2.Get("pass_soft_jesDown")	
		self.Sig20_f1_jesDown = self.s2.Get("fail_soft_jesDown")	


		self.s3 = TFile(sfile3, "READ")
		self.Sig25_p7_w = self.s3.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig25_f7_w = self.s3.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig25_p1 = self.s3.Get("pass_soft")	
		self.Sig25_f1 = self.s3.Get("fail_soft")	
		
		self.Sig25_p7_w_puUp = self.s3.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig25_f7_w_puUp = self.s3.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig25_p1_puUp = self.s3.Get("pass_soft_puUp")	
		self.Sig25_f1_puUp = self.s3.Get("fail_soft_puUp")	
		
		self.Sig25_p7_w_puDown = self.s3.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig25_f7_w_puDown = self.s3.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig25_p1_puDown = self.s3.Get("pass_soft_puDown")	
		self.Sig25_f1_puDown = self.s3.Get("fail_soft_puDown")	
		
		self.Sig25_p7_w_jerUp = self.s3.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig25_f7_w_jerUp = self.s3.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig25_p1_jerUp = self.s3.Get("pass_soft_jerUp")	
		self.Sig25_f1_jerUp = self.s3.Get("fail_soft_jerUp")	
		
		self.Sig25_p7_w_jerDown = self.s3.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig25_f7_w_jerDown = self.s3.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig25_p1_jerDown = self.s3.Get("pass_soft_jerDown")	
		self.Sig25_f1_jerDown = self.s3.Get("fail_soft_jerDown")	
		
		self.Sig25_p7_w_jesUp = self.s3.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig25_f7_w_jesUp = self.s3.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig25_p1_jesUp = self.s3.Get("pass_soft_jesUp")	
		self.Sig25_f1_jesUp = self.s3.Get("fail_soft_jesUp")	
		
		self.Sig25_p7_w_jesDown = self.s3.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig25_f7_w_jesDown = self.s3.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig25_p1_jesDown = self.s3.Get("pass_soft_jesDown")	
		self.Sig25_f1_jesDown = self.s3.Get("fail_soft_jesDown")	


		self.s4 = TFile(sfile4, "READ")
		self.Sig50_p7_w = self.s4.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig50_f7_w = self.s4.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig50_p1 = self.s4.Get("pass_soft")	
		self.Sig50_f1 = self.s4.Get("fail_soft")	
		
		self.Sig50_p7_w_puUp = self.s4.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig50_f7_w_puUp = self.s4.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig50_p1_puUp = self.s4.Get("pass_soft_puUp")	
		self.Sig50_f1_puUp = self.s4.Get("fail_soft_puUp")	
		
		self.Sig50_p7_w_puDown = self.s4.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig50_f7_w_puDown = self.s4.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig50_p1_puDown = self.s4.Get("pass_soft_puDown")	
		self.Sig50_f1_puDown = self.s4.Get("fail_soft_puDown")	
		
		self.Sig50_p7_w_jerUp = self.s4.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig50_f7_w_jerUp = self.s4.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig50_p1_jerUp = self.s4.Get("pass_soft_jerUp")	
		self.Sig50_f1_jerUp = self.s4.Get("fail_soft_jerUp")	
		
		self.Sig50_p7_w_jerDown = self.s4.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig50_f7_w_jerDown = self.s4.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig50_p1_jerDown = self.s4.Get("pass_soft_jerDown")	
		self.Sig50_f1_jerDown = self.s4.Get("fail_soft_jerDown")	
		
		self.Sig50_p7_w_jesUp = self.s4.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig50_f7_w_jesUp = self.s4.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig50_p1_jesUp = self.s4.Get("pass_soft_jesUp")	
		self.Sig50_f1_jesUp = self.s4.Get("fail_soft_jesUp")	
		
		self.Sig50_p7_w_jesDown = self.s4.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig50_f7_w_jesDown = self.s4.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig50_p1_jesDown = self.s4.Get("pass_soft_jesDown")	
		self.Sig50_f1_jesDown = self.s4.Get("fail_soft_jesDown")	

		self.s5 = TFile(sfile5, "READ")
		self.Sig75_p7_w = self.s5.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig75_f7_w = self.s5.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig75_p1 = self.s5.Get("pass_soft")	
		self.Sig75_f1 = self.s5.Get("fail_soft")	
		
		self.Sig75_p7_w_puUp = self.s5.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig75_f7_w_puUp = self.s5.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig75_p1_puUp = self.s5.Get("pass_soft_puUp")	
		self.Sig75_f1_puUp = self.s5.Get("fail_soft_puUp")	
		
		self.Sig75_p7_w_puDown = self.s5.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig75_f7_w_puDown = self.s5.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig75_p1_puDown = self.s5.Get("pass_soft_puDown")	
		self.Sig75_f1_puDown = self.s5.Get("fail_soft_puDown")	
		
		self.Sig75_p7_w_jerUp = self.s5.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig75_f7_w_jerUp = self.s5.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig75_p1_jerUp = self.s5.Get("pass_soft_jerUp")	
		self.Sig75_f1_jerUp = self.s5.Get("fail_soft_jerUp")	
		
		self.Sig75_p7_w_jerDown = self.s5.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig75_f7_w_jerDown = self.s5.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig75_p1_jerDown = self.s5.Get("pass_soft_jerDown")	
		self.Sig75_f1_jerDown = self.s5.Get("fail_soft_jerDown")	
		
		self.Sig75_p7_w_jesUp = self.s5.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig75_f7_w_jesUp = self.s5.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig75_p1_jesUp = self.s5.Get("pass_soft_jesUp")	
		self.Sig75_f1_jesUp = self.s5.Get("fail_soft_jesUp")	
		
		self.Sig75_p7_w_jesDown = self.s5.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig75_f7_w_jesDown = self.s5.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig75_p1_jesDown = self.s5.Get("pass_soft_jesDown")	
		self.Sig75_f1_jesDown = self.s5.Get("fail_soft_jesDown")	

		self.s6 = TFile(sfile6, "READ")
		self.Sig100_p7_w = self.s6.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig100_f7_w = self.s6.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig100_p1 = self.s6.Get("pass_soft")	
		self.Sig100_f1 = self.s6.Get("fail_soft")	
		
		self.Sig100_p7_w_puUp = self.s6.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig100_f7_w_puUp = self.s6.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig100_p1_puUp = self.s6.Get("pass_soft_puUp")	
		self.Sig100_f1_puUp = self.s6.Get("fail_soft_puUp")	
		
		self.Sig100_p7_w_puDown = self.s6.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig100_f7_w_puDown = self.s6.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig100_p1_puDown = self.s6.Get("pass_soft_puDown")	
		self.Sig100_f1_puDown = self.s6.Get("fail_soft_puDown")	
		
		self.Sig100_p7_w_jerUp = self.s6.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig100_f7_w_jerUp = self.s6.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig100_p1_jerUp = self.s6.Get("pass_soft_jerUp")	
		self.Sig100_f1_jerUp = self.s6.Get("fail_soft_jerUp")	
		
		self.Sig100_p7_w_jerDown = self.s6.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig100_f7_w_jerDown = self.s6.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig100_p1_jerDown = self.s6.Get("pass_soft_jerDown")	
		self.Sig100_f1_jerDown = self.s6.Get("fail_soft_jerDown")	
		
		self.Sig100_p7_w_jesUp = self.s6.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig100_f7_w_jesUp = self.s6.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig100_p1_jesUp = self.s6.Get("pass_soft_jesUp")	
		self.Sig100_f1_jesUp = self.s6.Get("fail_soft_jesUp")	
		
		self.Sig100_p7_w_jesDown = self.s6.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig100_f7_w_jesDown = self.s6.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig100_p1_jesDown = self.s6.Get("pass_soft_jesDown")	
		self.Sig100_f1_jesDown = self.s6.Get("fail_soft_jesDown")	

		self.s7 = TFile(sfile7, "READ")
		self.Sig125_p7_w = self.s7.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig125_f7_w = self.s7.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig125_p1 = self.s7.Get("pass_soft")	
		self.Sig125_f1 = self.s7.Get("fail_soft")	
		
		self.Sig125_p7_w_puUp = self.s7.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig125_f7_w_puUp = self.s7.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig125_p1_puUp = self.s7.Get("pass_soft_puUp")	
		self.Sig125_f1_puUp = self.s7.Get("fail_soft_puUp")	
		
		self.Sig125_p7_w_puDown = self.s7.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig125_f7_w_puDown = self.s7.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig125_p1_puDown = self.s7.Get("pass_soft_puDown")	
		self.Sig125_f1_puDown = self.s7.Get("fail_soft_puDown")	
		
		self.Sig125_p7_w_jerUp = self.s7.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig125_f7_w_jerUp = self.s7.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig125_p1_jerUp = self.s7.Get("pass_soft_jerUp")	
		self.Sig125_f1_jerUp = self.s7.Get("fail_soft_jerUp")	
		
		self.Sig125_p7_w_jerDown = self.s7.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig125_f7_w_jerDown = self.s7.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig125_p1_jerDown = self.s7.Get("pass_soft_jerDown")	
		self.Sig125_f1_jerDown = self.s7.Get("fail_soft_jerDown")	
		
		self.Sig125_p7_w_jesUp = self.s7.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig125_f7_w_jesUp = self.s7.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig125_p1_jesUp = self.s7.Get("pass_soft_jesUp")	
		self.Sig125_f1_jesUp = self.s7.Get("fail_soft_jesUp")	
		
		self.Sig125_p7_w_jesDown = self.s7.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig125_f7_w_jesDown = self.s7.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig125_p1_jesDown = self.s7.Get("pass_soft_jesDown")	
		self.Sig125_f1_jesDown = self.s7.Get("fail_soft_jesDown")	


		self.s8 = TFile(sfile8, "READ")
		self.Sig150_p7_w = self.s8.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig150_f7_w = self.s8.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig150_p1 = self.s8.Get("pass_soft")	
		self.Sig150_f1 = self.s8.Get("fail_soft")	
		
		self.Sig150_p7_w_puUp = self.s8.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig150_f7_w_puUp = self.s8.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig150_p1_puUp = self.s8.Get("pass_soft_puUp")	
		self.Sig150_f1_puUp = self.s8.Get("fail_soft_puUp")	
		
		self.Sig150_p7_w_puDown = self.s8.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig150_f7_w_puDown = self.s8.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig150_p1_puDown = self.s8.Get("pass_soft_puDown")	
		self.Sig150_f1_puDown = self.s8.Get("fail_soft_puDown")	
		
		self.Sig150_p7_w_jerUp = self.s8.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig150_f7_w_jerUp = self.s8.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig150_p1_jerUp = self.s8.Get("pass_soft_jerUp")	
		self.Sig150_f1_jerUp = self.s8.Get("fail_soft_jerUp")	
		
		self.Sig150_p7_w_jerDown = self.s8.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig150_f7_w_jerDown = self.s8.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig150_p1_jerDown = self.s8.Get("pass_soft_jerDown")	
		self.Sig150_f1_jerDown = self.s8.Get("fail_soft_jerDown")	
		
		self.Sig150_p7_w_jesUp = self.s8.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig150_f7_w_jesUp = self.s8.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig150_p1_jesUp = self.s8.Get("pass_soft_jesUp")	
		self.Sig150_f1_jesUp = self.s8.Get("fail_soft_jesUp")	
		
		self.Sig150_p7_w_jesDown = self.s8.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig150_f7_w_jesDown = self.s8.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig150_p1_jesDown = self.s8.Get("pass_soft_jesDown")	
		self.Sig150_f1_jesDown = self.s8.Get("fail_soft_jesDown")	




		self.s1_APV = TFile(sfile1_APV, "READ")
		self.Sig10_APV_p7_w = self.s1_APV.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig10_APV_f7_w = self.s1_APV.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig10_APV_p1 = self.s1_APV.Get("pass_soft")	
		self.Sig10_APV_f1 = self.s1_APV.Get("fail_soft")	
		
		self.Sig10_APV_p7_w_puUp = self.s1_APV.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig10_APV_f7_w_puUp = self.s1_APV.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig10_APV_p1_puUp = self.s1_APV.Get("pass_soft_puUp")	
		self.Sig10_APV_f1_puUp = self.s1_APV.Get("fail_soft_puUp")	
		
		self.Sig10_APV_p7_w_puDown = self.s1_APV.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig10_APV_f7_w_puDown = self.s1_APV.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig10_APV_p1_puDown = self.s1_APV.Get("pass_soft_puDown")	
		self.Sig10_APV_f1_puDown = self.s1_APV.Get("fail_soft_puDown")	
		
		self.Sig10_APV_p7_w_jerUp = self.s1_APV.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig10_APV_f7_w_jerUp = self.s1_APV.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig10_APV_p1_jerUp = self.s1_APV.Get("pass_soft_jerUp")	
		self.Sig10_APV_f1_jerUp = self.s1_APV.Get("fail_soft_jerUp")	
		
		self.Sig10_APV_p7_w_jerDown = self.s1_APV.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig10_APV_f7_w_jerDown = self.s1_APV.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig10_APV_p1_jerDown = self.s1_APV.Get("pass_soft_jerDown")	
		self.Sig10_APV_f1_jerDown = self.s1_APV.Get("fail_soft_jerDown")	
		
		self.Sig10_APV_p7_w_jesUp = self.s1_APV.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig10_APV_f7_w_jesUp = self.s1_APV.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig10_APV_p1_jesUp = self.s1_APV.Get("pass_soft_jesUp")	
		self.Sig10_APV_f1_jesUp = self.s1_APV.Get("fail_soft_jesUp")	
		
		self.Sig10_APV_p7_w_jesDown = self.s1_APV.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig10_APV_f7_w_jesDown = self.s1_APV.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig10_APV_p1_jesDown = self.s1_APV.Get("pass_soft_jesDown")	
		self.Sig10_APV_f1_jesDown = self.s1_APV.Get("fail_soft_jesDown")	



		self.s2_APV = TFile(sfile2_APV, "READ")
		self.Sig20_APV_p7_w = self.s2_APV.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig20_APV_f7_w = self.s2_APV.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig20_APV_p1 = self.s2_APV.Get("pass_soft")	
		self.Sig20_APV_f1 = self.s2_APV.Get("fail_soft")	
		
		self.Sig20_APV_p7_w_puUp = self.s2_APV.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig20_APV_f7_w_puUp = self.s2_APV.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig20_APV_p1_puUp = self.s2_APV.Get("pass_soft_puUp")	
		self.Sig20_APV_f1_puUp = self.s2_APV.Get("fail_soft_puUp")	
		
		self.Sig20_APV_p7_w_puDown = self.s2_APV.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig20_APV_f7_w_puDown = self.s2_APV.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig20_APV_p1_puDown = self.s2_APV.Get("pass_soft_puDown")	
		self.Sig20_APV_f1_puDown = self.s2_APV.Get("fail_soft_puDown")	
		
		self.Sig20_APV_p7_w_jerUp = self.s2_APV.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig20_APV_f7_w_jerUp = self.s2_APV.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig20_APV_p1_jerUp = self.s2_APV.Get("pass_soft_jerUp")	
		self.Sig20_APV_f1_jerUp = self.s2_APV.Get("fail_soft_jerUp")	
		
		self.Sig20_APV_p7_w_jerDown = self.s2_APV.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig20_APV_f7_w_jerDown = self.s2_APV.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig20_APV_p1_jerDown = self.s2_APV.Get("pass_soft_jerDown")	
		self.Sig20_APV_f1_jerDown = self.s2_APV.Get("fail_soft_jerDown")	
		
		self.Sig20_APV_p7_w_jesUp = self.s2_APV.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig20_APV_f7_w_jesUp = self.s2_APV.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig20_APV_p1_jesUp = self.s2_APV.Get("pass_soft_jesUp")	
		self.Sig20_APV_f1_jesUp = self.s2_APV.Get("fail_soft_jesUp")	
		
		self.Sig20_APV_p7_w_jesDown = self.s2_APV.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig20_APV_f7_w_jesDown = self.s2_APV.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig20_APV_p1_jesDown = self.s2_APV.Get("pass_soft_jesDown")	
		self.Sig20_APV_f1_jesDown = self.s2_APV.Get("fail_soft_jesDown")	


		self.s3_APV = TFile(sfile3_APV, "READ")
		self.Sig25_APV_p7_w = self.s3_APV.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig25_APV_f7_w = self.s3_APV.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig25_APV_p1 = self.s3_APV.Get("pass_soft")	
		self.Sig25_APV_f1 = self.s3_APV.Get("fail_soft")	
		
		self.Sig25_APV_p7_w_puUp = self.s3_APV.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig25_APV_f7_w_puUp = self.s3_APV.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig25_APV_p1_puUp = self.s3_APV.Get("pass_soft_puUp")	
		self.Sig25_APV_f1_puUp = self.s3_APV.Get("fail_soft_puUp")	
		
		self.Sig25_APV_p7_w_puDown = self.s3_APV.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig25_APV_f7_w_puDown = self.s3_APV.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig25_APV_p1_puDown = self.s3_APV.Get("pass_soft_puDown")	
		self.Sig25_APV_f1_puDown = self.s3_APV.Get("fail_soft_puDown")	
		
		self.Sig25_APV_p7_w_jerUp = self.s3_APV.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig25_APV_f7_w_jerUp = self.s3_APV.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig25_APV_p1_jerUp = self.s3_APV.Get("pass_soft_jerUp")	
		self.Sig25_APV_f1_jerUp = self.s3_APV.Get("fail_soft_jerUp")	
		
		self.Sig25_APV_p7_w_jerDown = self.s3_APV.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig25_APV_f7_w_jerDown = self.s3_APV.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig25_APV_p1_jerDown = self.s3_APV.Get("pass_soft_jerDown")	
		self.Sig25_APV_f1_jerDown = self.s3_APV.Get("fail_soft_jerDown")	
		
		self.Sig25_APV_p7_w_jesUp = self.s3_APV.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig25_APV_f7_w_jesUp = self.s3_APV.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig25_APV_p1_jesUp = self.s3_APV.Get("pass_soft_jesUp")	
		self.Sig25_APV_f1_jesUp = self.s3_APV.Get("fail_soft_jesUp")	
		
		self.Sig25_APV_p7_w_jesDown = self.s3_APV.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig25_APV_f7_w_jesDown = self.s3_APV.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig25_APV_p1_jesDown = self.s3_APV.Get("pass_soft_jesDown")	
		self.Sig25_APV_f1_jesDown = self.s3_APV.Get("fail_soft_jesDown")	


		self.s4_APV = TFile(sfile4_APV, "READ")
		self.Sig50_APV_p7_w = self.s4_APV.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig50_APV_f7_w = self.s4_APV.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig50_APV_p1 = self.s4_APV.Get("pass_soft")	
		self.Sig50_APV_f1 = self.s4_APV.Get("fail_soft")	
		
		self.Sig50_APV_p7_w_puUp = self.s4_APV.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig50_APV_f7_w_puUp = self.s4_APV.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig50_APV_p1_puUp = self.s4_APV.Get("pass_soft_puUp")	
		self.Sig50_APV_f1_puUp = self.s4_APV.Get("fail_soft_puUp")	
		
		self.Sig50_APV_p7_w_puDown = self.s4_APV.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig50_APV_f7_w_puDown = self.s4_APV.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig50_APV_p1_puDown = self.s4_APV.Get("pass_soft_puDown")	
		self.Sig50_APV_f1_puDown = self.s4_APV.Get("fail_soft_puDown")	
		
		self.Sig50_APV_p7_w_jerUp = self.s4_APV.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig50_APV_f7_w_jerUp = self.s4_APV.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig50_APV_p1_jerUp = self.s4_APV.Get("pass_soft_jerUp")	
		self.Sig50_APV_f1_jerUp = self.s4_APV.Get("fail_soft_jerUp")	
		
		self.Sig50_APV_p7_w_jerDown = self.s4_APV.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig50_APV_f7_w_jerDown = self.s4_APV.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig50_APV_p1_jerDown = self.s4_APV.Get("pass_soft_jerDown")	
		self.Sig50_APV_f1_jerDown = self.s4_APV.Get("fail_soft_jerDown")	
		
		self.Sig50_APV_p7_w_jesUp = self.s4_APV.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig50_APV_f7_w_jesUp = self.s4_APV.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig50_APV_p1_jesUp = self.s4_APV.Get("pass_soft_jesUp")	
		self.Sig50_APV_f1_jesUp = self.s4_APV.Get("fail_soft_jesUp")	
		
		self.Sig50_APV_p7_w_jesDown = self.s4_APV.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig50_APV_f7_w_jesDown = self.s4_APV.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig50_APV_p1_jesDown = self.s4_APV.Get("pass_soft_jesDown")	
		self.Sig50_APV_f1_jesDown = self.s4_APV.Get("fail_soft_jesDown")	

		self.s5_APV = TFile(sfile5_APV, "READ")
		self.Sig75_APV_p7_w = self.s5_APV.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig75_APV_f7_w = self.s5_APV.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig75_APV_p1 = self.s5_APV.Get("pass_soft")	
		self.Sig75_APV_f1 = self.s5_APV.Get("fail_soft")	
		
		self.Sig75_APV_p7_w_puUp = self.s5_APV.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig75_APV_f7_w_puUp = self.s5_APV.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig75_APV_p1_puUp = self.s5_APV.Get("pass_soft_puUp")	
		self.Sig75_APV_f1_puUp = self.s5_APV.Get("fail_soft_puUp")	
		
		self.Sig75_APV_p7_w_puDown = self.s5_APV.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig75_APV_f7_w_puDown = self.s5_APV.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig75_APV_p1_puDown = self.s5_APV.Get("pass_soft_puDown")	
		self.Sig75_APV_f1_puDown = self.s5_APV.Get("fail_soft_puDown")	
		
		self.Sig75_APV_p7_w_jerUp = self.s5_APV.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig75_APV_f7_w_jerUp = self.s5_APV.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig75_APV_p1_jerUp = self.s5_APV.Get("pass_soft_jerUp")	
		self.Sig75_APV_f1_jerUp = self.s5_APV.Get("fail_soft_jerUp")	
		
		self.Sig75_APV_p7_w_jerDown = self.s5_APV.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig75_APV_f7_w_jerDown = self.s5_APV.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig75_APV_p1_jerDown = self.s5_APV.Get("pass_soft_jerDown")	
		self.Sig75_APV_f1_jerDown = self.s5_APV.Get("fail_soft_jerDown")	
		
		self.Sig75_APV_p7_w_jesUp = self.s5_APV.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig75_APV_f7_w_jesUp = self.s5_APV.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig75_APV_p1_jesUp = self.s5_APV.Get("pass_soft_jesUp")	
		self.Sig75_APV_f1_jesUp = self.s5_APV.Get("fail_soft_jesUp")	
		
		self.Sig75_APV_p7_w_jesDown = self.s5_APV.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig75_APV_f7_w_jesDown = self.s5_APV.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig75_APV_p1_jesDown = self.s5_APV.Get("pass_soft_jesDown")	
		self.Sig75_APV_f1_jesDown = self.s5_APV.Get("fail_soft_jesDown")	

		self.s6_APV = TFile(sfile6_APV, "READ")
		self.Sig100_APV_p7_w = self.s6_APV.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig100_APV_f7_w = self.s6_APV.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig100_APV_p1 = self.s6_APV.Get("pass_soft")	
		self.Sig100_APV_f1 = self.s6_APV.Get("fail_soft")	
		
		self.Sig100_APV_p7_w_puUp = self.s6_APV.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig100_APV_f7_w_puUp = self.s6_APV.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig100_APV_p1_puUp = self.s6_APV.Get("pass_soft_puUp")	
		self.Sig100_APV_f1_puUp = self.s6_APV.Get("fail_soft_puUp")	
		
		self.Sig100_APV_p7_w_puDown = self.s6_APV.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig100_APV_f7_w_puDown = self.s6_APV.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig100_APV_p1_puDown = self.s6_APV.Get("pass_soft_puDown")	
		self.Sig100_APV_f1_puDown = self.s6_APV.Get("fail_soft_puDown")	
		
		self.Sig100_APV_p7_w_jerUp = self.s6_APV.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig100_APV_f7_w_jerUp = self.s6_APV.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig100_APV_p1_jerUp = self.s6_APV.Get("pass_soft_jerUp")	
		self.Sig100_APV_f1_jerUp = self.s6_APV.Get("fail_soft_jerUp")	
		
		self.Sig100_APV_p7_w_jerDown = self.s6_APV.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig100_APV_f7_w_jerDown = self.s6_APV.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig100_APV_p1_jerDown = self.s6_APV.Get("pass_soft_jerDown")	
		self.Sig100_APV_f1_jerDown = self.s6_APV.Get("fail_soft_jerDown")	
		
		self.Sig100_APV_p7_w_jesUp = self.s6_APV.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig100_APV_f7_w_jesUp = self.s6_APV.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig100_APV_p1_jesUp = self.s6_APV.Get("pass_soft_jesUp")	
		self.Sig100_APV_f1_jesUp = self.s6_APV.Get("fail_soft_jesUp")	
		
		self.Sig100_APV_p7_w_jesDown = self.s6_APV.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig100_APV_f7_w_jesDown = self.s6_APV.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig100_APV_p1_jesDown = self.s6_APV.Get("pass_soft_jesDown")	
		self.Sig100_APV_f1_jesDown = self.s6_APV.Get("fail_soft_jesDown")	

		self.s7_APV = TFile(sfile7_APV, "READ")
		self.Sig125_APV_p7_w = self.s7_APV.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig125_APV_f7_w = self.s7_APV.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig125_APV_p1 = self.s7_APV.Get("pass_soft")	
		self.Sig125_APV_f1 = self.s7_APV.Get("fail_soft")	
		
		self.Sig125_APV_p7_w_puUp = self.s7_APV.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig125_APV_f7_w_puUp = self.s7_APV.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig125_APV_p1_puUp = self.s7_APV.Get("pass_soft_puUp")	
		self.Sig125_APV_f1_puUp = self.s7_APV.Get("fail_soft_puUp")	
		
		self.Sig125_APV_p7_w_puDown = self.s7_APV.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig125_APV_f7_w_puDown = self.s7_APV.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig125_APV_p1_puDown = self.s7_APV.Get("pass_soft_puDown")	
		self.Sig125_APV_f1_puDown = self.s7_APV.Get("fail_soft_puDown")	
		
		self.Sig125_APV_p7_w_jerUp = self.s7_APV.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig125_APV_f7_w_jerUp = self.s7_APV.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig125_APV_p1_jerUp = self.s7_APV.Get("pass_soft_jerUp")	
		self.Sig125_APV_f1_jerUp = self.s7_APV.Get("fail_soft_jerUp")	
		
		self.Sig125_APV_p7_w_jerDown = self.s7_APV.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig125_APV_f7_w_jerDown = self.s7_APV.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig125_APV_p1_jerDown = self.s7_APV.Get("pass_soft_jerDown")	
		self.Sig125_APV_f1_jerDown = self.s7_APV.Get("fail_soft_jerDown")	
		
		self.Sig125_APV_p7_w_jesUp = self.s7_APV.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig125_APV_f7_w_jesUp = self.s7_APV.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig125_APV_p1_jesUp = self.s7_APV.Get("pass_soft_jesUp")	
		self.Sig125_APV_f1_jesUp = self.s7_APV.Get("fail_soft_jesUp")	
		
		self.Sig125_APV_p7_w_jesDown = self.s7_APV.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig125_APV_f7_w_jesDown = self.s7_APV.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig125_APV_p1_jesDown = self.s7_APV.Get("pass_soft_jesDown")	
		self.Sig125_APV_f1_jesDown = self.s7_APV.Get("fail_soft_jesDown")	


		self.s8_APV = TFile(sfile8_APV, "READ")
		self.Sig150_APV_p7_w = self.s8_APV.Get("jet_pt_soft_pass_wide11_wide")
		self.Sig150_APV_f7_w = self.s8_APV.Get("jet_pt_soft_fail_wide11_wide")
		
		self.Sig150_APV_p1 = self.s8_APV.Get("pass_soft")	
		self.Sig150_APV_f1 = self.s8_APV.Get("fail_soft")	
		
		self.Sig150_APV_p7_w_puUp = self.s8_APV.Get("jet_pt_soft_pass_wide11_wide_puUp")
		self.Sig150_APV_f7_w_puUp = self.s8_APV.Get("jet_pt_soft_fail_wide11_wide_puUp")
		self.Sig150_APV_p1_puUp = self.s8_APV.Get("pass_soft_puUp")	
		self.Sig150_APV_f1_puUp = self.s8_APV.Get("fail_soft_puUp")	
		
		self.Sig150_APV_p7_w_puDown = self.s8_APV.Get("jet_pt_soft_pass_wide11_wide_puDown")
		self.Sig150_APV_f7_w_puDown = self.s8_APV.Get("jet_pt_soft_fail_wide11_wide_puDown")
		self.Sig150_APV_p1_puDown = self.s8_APV.Get("pass_soft_puDown")	
		self.Sig150_APV_f1_puDown = self.s8_APV.Get("fail_soft_puDown")	
		
		self.Sig150_APV_p7_w_jerUp = self.s8_APV.Get("jet_pt_soft_pass_wide11_wide_jerUp")
		self.Sig150_APV_f7_w_jerUp = self.s8_APV.Get("jet_pt_soft_fail_wide11_wide_jerUp")
		self.Sig150_APV_p1_jerUp = self.s8_APV.Get("pass_soft_jerUp")	
		self.Sig150_APV_f1_jerUp = self.s8_APV.Get("fail_soft_jerUp")	
		
		self.Sig150_APV_p7_w_jerDown = self.s8_APV.Get("jet_pt_soft_pass_wide11_wide_jerDown")
		self.Sig150_APV_f7_w_jerDown = self.s8_APV.Get("jet_pt_soft_fail_wide11_wide_jerDown")
		self.Sig150_APV_p1_jerDown = self.s8_APV.Get("pass_soft_jerDown")	
		self.Sig150_APV_f1_jerDown = self.s8_APV.Get("fail_soft_jerDown")	
		
		self.Sig150_APV_p7_w_jesUp = self.s8_APV.Get("jet_pt_soft_pass_wide11_wide_jesUp")
		self.Sig150_APV_f7_w_jesUp = self.s8_APV.Get("jet_pt_soft_fail_wide11_wide_jesUp")
		self.Sig150_APV_p1_jesUp = self.s8_APV.Get("pass_soft_jesUp")	
		self.Sig150_APV_f1_jesUp = self.s8_APV.Get("fail_soft_jesUp")	
		
		self.Sig150_APV_p7_w_jesDown = self.s8_APV.Get("jet_pt_soft_pass_wide11_wide_jesDown")
		self.Sig150_APV_f7_w_jesDown = self.s8_APV.Get("jet_pt_soft_fail_wide11_wide_jesDown")
		self.Sig150_APV_p1_jesDown = self.s8_APV.Get("pass_soft_jesDown")	
		self.Sig150_APV_f1_jesDown = self.s8_APV.Get("fail_soft_jesDown")	


		self.Sig10_p7_w.Add(self.Sig10_APV_p7_w)
		self.Sig10_f7_w.Add(self.Sig10_APV_f7_w)
		self.Sig10_p1.Add(self.Sig10_APV_p1)
		self.Sig10_f1.Add(self.Sig10_APV_f1)
		
		self.Sig10_p7_w_puUp.Add(self.Sig10_APV_p7_w_puUp)
		self.Sig10_f7_w_puUp.Add(self.Sig10_APV_f7_w_puUp)
		self.Sig10_p1_puUp.Add(self.Sig10_APV_p1_puUp)
		self.Sig10_f1_puUp.Add(self.Sig10_APV_f1_puUp)
		
		self.Sig10_p7_w_puDown.Add(self.Sig10_APV_p7_w_puDown)
		self.Sig10_f7_w_puDown.Add(self.Sig10_APV_f7_w_puDown)
		self.Sig10_p1_puDown.Add(self.Sig10_APV_p1_puDown)
		self.Sig10_f1_puDown.Add(self.Sig10_APV_f1_puDown)
		
		self.Sig10_p7_w_jerUp.Add(self.Sig10_APV_p7_w_jerUp)
		self.Sig10_f7_w_jerUp.Add(self.Sig10_APV_f7_w_jerUp)
		self.Sig10_p1_jerUp.Add(self.Sig10_APV_p1_jerUp)
		self.Sig10_f1_jerUp.Add(self.Sig10_APV_f1_jerUp)
		
		self.Sig10_p7_w_jerDown.Add(self.Sig10_APV_p7_w_jerDown)
		self.Sig10_f7_w_jerDown.Add(self.Sig10_APV_f7_w_jerDown)
		self.Sig10_p1_jerDown.Add(self.Sig10_APV_p1_jerDown)
		self.Sig10_f1_jerDown.Add(self.Sig10_APV_f1_jerDown)

		self.Sig10_p7_w_jesUp.Add(self.Sig10_APV_p7_w_jesUp)
		self.Sig10_f7_w_jesUp.Add(self.Sig10_APV_f7_w_jesUp)
		self.Sig10_p1_jesUp.Add(self.Sig10_APV_p1_jesUp)
		self.Sig10_f1_jesUp.Add(self.Sig10_APV_f1_jesUp)
		
		self.Sig10_p7_w_jesDown.Add(self.Sig10_APV_p7_w_jesDown)
		self.Sig10_f7_w_jesDown.Add(self.Sig10_APV_f7_w_jesDown)
		self.Sig10_p1_jesDown.Add(self.Sig10_APV_p1_jesDown)
		self.Sig10_f1_jesDown.Add(self.Sig10_APV_f1_jesDown)


		self.Sig20_p7_w.Add(self.Sig20_APV_p7_w)
		self.Sig20_f7_w.Add(self.Sig20_APV_f7_w)
		self.Sig20_p1.Add(self.Sig20_APV_p1)
		self.Sig20_f1.Add(self.Sig20_APV_f1)
		
		self.Sig20_p7_w_puUp.Add(self.Sig20_APV_p7_w_puUp)
		self.Sig20_f7_w_puUp.Add(self.Sig20_APV_f7_w_puUp)
		self.Sig20_p1_puUp.Add(self.Sig20_APV_p1_puUp)
		self.Sig20_f1_puUp.Add(self.Sig20_APV_f1_puUp)
		
		self.Sig20_p7_w_puDown.Add(self.Sig20_APV_p7_w_puDown)
		self.Sig20_f7_w_puDown.Add(self.Sig20_APV_f7_w_puDown)
		self.Sig20_p1_puDown.Add(self.Sig20_APV_p1_puDown)
		self.Sig20_f1_puDown.Add(self.Sig20_APV_f1_puDown)
		
		self.Sig20_p7_w_jerUp.Add(self.Sig20_APV_p7_w_jerUp)
		self.Sig20_f7_w_jerUp.Add(self.Sig20_APV_f7_w_jerUp)
		self.Sig20_p1_jerUp.Add(self.Sig20_APV_p1_jerUp)
		self.Sig20_f1_jerUp.Add(self.Sig20_APV_f1_jerUp)
		
		self.Sig20_p7_w_jerDown.Add(self.Sig20_APV_p7_w_jerDown)
		self.Sig20_f7_w_jerDown.Add(self.Sig20_APV_f7_w_jerDown)
		self.Sig20_p1_jerDown.Add(self.Sig20_APV_p1_jerDown)
		self.Sig20_f1_jerDown.Add(self.Sig20_APV_f1_jerDown)

		self.Sig20_p7_w_jesUp.Add(self.Sig20_APV_p7_w_jesUp)
		self.Sig20_f7_w_jesUp.Add(self.Sig20_APV_f7_w_jesUp)
		self.Sig20_p1_jesUp.Add(self.Sig20_APV_p1_jesUp)
		self.Sig20_f1_jesUp.Add(self.Sig20_APV_f1_jesUp)
		
		self.Sig20_p7_w_jesDown.Add(self.Sig20_APV_p7_w_jesDown)
		self.Sig20_f7_w_jesDown.Add(self.Sig20_APV_f7_w_jesDown)
		self.Sig20_p1_jesDown.Add(self.Sig20_APV_p1_jesDown)
		self.Sig20_f1_jesDown.Add(self.Sig20_APV_f1_jesDown)

		self.Sig25_p7_w.Add(self.Sig25_APV_p7_w)
		self.Sig25_f7_w.Add(self.Sig25_APV_f7_w)
		self.Sig25_p1.Add(self.Sig25_APV_p1)
		self.Sig25_f1.Add(self.Sig25_APV_f1)
		
		self.Sig25_p7_w_puUp.Add(self.Sig25_APV_p7_w_puUp)
		self.Sig25_f7_w_puUp.Add(self.Sig25_APV_f7_w_puUp)
		self.Sig25_p1_puUp.Add(self.Sig25_APV_p1_puUp)
		self.Sig25_f1_puUp.Add(self.Sig25_APV_f1_puUp)
		
		self.Sig25_p7_w_puDown.Add(self.Sig25_APV_p7_w_puDown)
		self.Sig25_f7_w_puDown.Add(self.Sig25_APV_f7_w_puDown)
		self.Sig25_p1_puDown.Add(self.Sig25_APV_p1_puDown)
		self.Sig25_f1_puDown.Add(self.Sig25_APV_f1_puDown)
		
		self.Sig25_p7_w_jerUp.Add(self.Sig25_APV_p7_w_jerUp)
		self.Sig25_f7_w_jerUp.Add(self.Sig25_APV_f7_w_jerUp)
		self.Sig25_p1_jerUp.Add(self.Sig25_APV_p1_jerUp)
		self.Sig25_f1_jerUp.Add(self.Sig25_APV_f1_jerUp)
		
		self.Sig25_p7_w_jerDown.Add(self.Sig25_APV_p7_w_jerDown)
		self.Sig25_f7_w_jerDown.Add(self.Sig25_APV_f7_w_jerDown)
		self.Sig25_p1_jerDown.Add(self.Sig25_APV_p1_jerDown)
		self.Sig25_f1_jerDown.Add(self.Sig25_APV_f1_jerDown)

		self.Sig25_p7_w_jesUp.Add(self.Sig25_APV_p7_w_jesUp)
		self.Sig25_f7_w_jesUp.Add(self.Sig25_APV_f7_w_jesUp)
		self.Sig25_p1_jesUp.Add(self.Sig25_APV_p1_jesUp)
		self.Sig25_f1_jesUp.Add(self.Sig25_APV_f1_jesUp)
		
		self.Sig25_p7_w_jesDown.Add(self.Sig25_APV_p7_w_jesDown)
		self.Sig25_f7_w_jesDown.Add(self.Sig25_APV_f7_w_jesDown)
		self.Sig25_p1_jesDown.Add(self.Sig25_APV_p1_jesDown)
		self.Sig25_f1_jesDown.Add(self.Sig25_APV_f1_jesDown)

		self.Sig50_p7_w.Add(self.Sig50_APV_p7_w)
		self.Sig50_f7_w.Add(self.Sig50_APV_f7_w)
		self.Sig50_p1.Add(self.Sig50_APV_p1)
		self.Sig50_f1.Add(self.Sig50_APV_f1)
		
		self.Sig50_p7_w_puUp.Add(self.Sig50_APV_p7_w_puUp)
		self.Sig50_f7_w_puUp.Add(self.Sig50_APV_f7_w_puUp)
		self.Sig50_p1_puUp.Add(self.Sig50_APV_p1_puUp)
		self.Sig50_f1_puUp.Add(self.Sig50_APV_f1_puUp)
		
		self.Sig50_p7_w_puDown.Add(self.Sig50_APV_p7_w_puDown)
		self.Sig50_f7_w_puDown.Add(self.Sig50_APV_f7_w_puDown)
		self.Sig50_p1_puDown.Add(self.Sig50_APV_p1_puDown)
		self.Sig50_f1_puDown.Add(self.Sig50_APV_f1_puDown)
		
		self.Sig50_p7_w_jerUp.Add(self.Sig50_APV_p7_w_jerUp)
		self.Sig50_f7_w_jerUp.Add(self.Sig50_APV_f7_w_jerUp)
		self.Sig50_p1_jerUp.Add(self.Sig50_APV_p1_jerUp)
		self.Sig50_f1_jerUp.Add(self.Sig50_APV_f1_jerUp)
		
		self.Sig50_p7_w_jerDown.Add(self.Sig50_APV_p7_w_jerDown)
		self.Sig50_f7_w_jerDown.Add(self.Sig50_APV_f7_w_jerDown)
		self.Sig50_p1_jerDown.Add(self.Sig50_APV_p1_jerDown)
		self.Sig50_f1_jerDown.Add(self.Sig50_APV_f1_jerDown)

		self.Sig50_p7_w_jesUp.Add(self.Sig50_APV_p7_w_jesUp)
		self.Sig50_f7_w_jesUp.Add(self.Sig50_APV_f7_w_jesUp)
		self.Sig50_p1_jesUp.Add(self.Sig50_APV_p1_jesUp)
		self.Sig50_f1_jesUp.Add(self.Sig50_APV_f1_jesUp)
		
		self.Sig50_p7_w_jesDown.Add(self.Sig50_APV_p7_w_jesDown)
		self.Sig50_f7_w_jesDown.Add(self.Sig50_APV_f7_w_jesDown)
		self.Sig50_p1_jesDown.Add(self.Sig50_APV_p1_jesDown)
		self.Sig50_f1_jesDown.Add(self.Sig50_APV_f1_jesDown)

		self.Sig75_p7_w.Add(self.Sig75_APV_p7_w)
		self.Sig75_f7_w.Add(self.Sig75_APV_f7_w)
		self.Sig75_p1.Add(self.Sig75_APV_p1)
		self.Sig75_f1.Add(self.Sig75_APV_f1)
		
		self.Sig75_p7_w_puUp.Add(self.Sig75_APV_p7_w_puUp)
		self.Sig75_f7_w_puUp.Add(self.Sig75_APV_f7_w_puUp)
		self.Sig75_p1_puUp.Add(self.Sig75_APV_p1_puUp)
		self.Sig75_f1_puUp.Add(self.Sig75_APV_f1_puUp)
		
		self.Sig75_p7_w_puDown.Add(self.Sig75_APV_p7_w_puDown)
		self.Sig75_f7_w_puDown.Add(self.Sig75_APV_f7_w_puDown)
		self.Sig75_p1_puDown.Add(self.Sig75_APV_p1_puDown)
		self.Sig75_f1_puDown.Add(self.Sig75_APV_f1_puDown)
		
		self.Sig75_p7_w_jerUp.Add(self.Sig75_APV_p7_w_jerUp)
		self.Sig75_f7_w_jerUp.Add(self.Sig75_APV_f7_w_jerUp)
		self.Sig75_p1_jerUp.Add(self.Sig75_APV_p1_jerUp)
		self.Sig75_f1_jerUp.Add(self.Sig75_APV_f1_jerUp)
		
		self.Sig75_p7_w_jerDown.Add(self.Sig75_APV_p7_w_jerDown)
		self.Sig75_f7_w_jerDown.Add(self.Sig75_APV_f7_w_jerDown)
		self.Sig75_p1_jerDown.Add(self.Sig75_APV_p1_jerDown)
		self.Sig75_f1_jerDown.Add(self.Sig75_APV_f1_jerDown)

		self.Sig75_p7_w_jesUp.Add(self.Sig75_APV_p7_w_jesUp)
		self.Sig75_f7_w_jesUp.Add(self.Sig75_APV_f7_w_jesUp)
		self.Sig75_p1_jesUp.Add(self.Sig75_APV_p1_jesUp)
		self.Sig75_f1_jesUp.Add(self.Sig75_APV_f1_jesUp)
		
		self.Sig75_p7_w_jesDown.Add(self.Sig75_APV_p7_w_jesDown)
		self.Sig75_f7_w_jesDown.Add(self.Sig75_APV_f7_w_jesDown)
		self.Sig75_p1_jesDown.Add(self.Sig75_APV_p1_jesDown)
		self.Sig75_f1_jesDown.Add(self.Sig75_APV_f1_jesDown)

		self.Sig100_p7_w.Add(self.Sig100_APV_p7_w)
		self.Sig100_f7_w.Add(self.Sig100_APV_f7_w)
		self.Sig100_p1.Add(self.Sig100_APV_p1)
		self.Sig100_f1.Add(self.Sig100_APV_f1)
		
		self.Sig100_p7_w_puUp.Add(self.Sig100_APV_p7_w_puUp)
		self.Sig100_f7_w_puUp.Add(self.Sig100_APV_f7_w_puUp)
		self.Sig100_p1_puUp.Add(self.Sig100_APV_p1_puUp)
		self.Sig100_f1_puUp.Add(self.Sig100_APV_f1_puUp)
		
		self.Sig100_p7_w_puDown.Add(self.Sig100_APV_p7_w_puDown)
		self.Sig100_f7_w_puDown.Add(self.Sig100_APV_f7_w_puDown)
		self.Sig100_p1_puDown.Add(self.Sig100_APV_p1_puDown)
		self.Sig100_f1_puDown.Add(self.Sig100_APV_f1_puDown)
		
		self.Sig100_p7_w_jerUp.Add(self.Sig100_APV_p7_w_jerUp)
		self.Sig100_f7_w_jerUp.Add(self.Sig100_APV_f7_w_jerUp)
		self.Sig100_p1_jerUp.Add(self.Sig100_APV_p1_jerUp)
		self.Sig100_f1_jerUp.Add(self.Sig100_APV_f1_jerUp)
		
		self.Sig100_p7_w_jerDown.Add(self.Sig100_APV_p7_w_jerDown)
		self.Sig100_f7_w_jerDown.Add(self.Sig100_APV_f7_w_jerDown)
		self.Sig100_p1_jerDown.Add(self.Sig100_APV_p1_jerDown)
		self.Sig100_f1_jerDown.Add(self.Sig100_APV_f1_jerDown)

		self.Sig100_p7_w_jesUp.Add(self.Sig100_APV_p7_w_jesUp)
		self.Sig100_f7_w_jesUp.Add(self.Sig100_APV_f7_w_jesUp)
		self.Sig100_p1_jesUp.Add(self.Sig100_APV_p1_jesUp)
		self.Sig100_f1_jesUp.Add(self.Sig100_APV_f1_jesUp)
		
		self.Sig100_p7_w_jesDown.Add(self.Sig100_APV_p7_w_jesDown)
		self.Sig100_f7_w_jesDown.Add(self.Sig100_APV_f7_w_jesDown)
		self.Sig100_p1_jesDown.Add(self.Sig100_APV_p1_jesDown)
		self.Sig100_f1_jesDown.Add(self.Sig100_APV_f1_jesDown)

		self.Sig125_p7_w.Add(self.Sig125_APV_p7_w)
		self.Sig125_f7_w.Add(self.Sig125_APV_f7_w)
		self.Sig125_p1.Add(self.Sig125_APV_p1)
		self.Sig125_f1.Add(self.Sig125_APV_f1)
		
		self.Sig125_p7_w_puUp.Add(self.Sig125_APV_p7_w_puUp)
		self.Sig125_f7_w_puUp.Add(self.Sig125_APV_f7_w_puUp)
		self.Sig125_p1_puUp.Add(self.Sig125_APV_p1_puUp)
		self.Sig125_f1_puUp.Add(self.Sig125_APV_f1_puUp)
		
		self.Sig125_p7_w_puDown.Add(self.Sig125_APV_p7_w_puDown)
		self.Sig125_f7_w_puDown.Add(self.Sig125_APV_f7_w_puDown)
		self.Sig125_p1_puDown.Add(self.Sig125_APV_p1_puDown)
		self.Sig125_f1_puDown.Add(self.Sig125_APV_f1_puDown)
		
		self.Sig125_p7_w_jerUp.Add(self.Sig125_APV_p7_w_jerUp)
		self.Sig125_f7_w_jerUp.Add(self.Sig125_APV_f7_w_jerUp)
		self.Sig125_p1_jerUp.Add(self.Sig125_APV_p1_jerUp)
		self.Sig125_f1_jerUp.Add(self.Sig125_APV_f1_jerUp)
		
		self.Sig125_p7_w_jerDown.Add(self.Sig125_APV_p7_w_jerDown)
		self.Sig125_f7_w_jerDown.Add(self.Sig125_APV_f7_w_jerDown)
		self.Sig125_p1_jerDown.Add(self.Sig125_APV_p1_jerDown)
		self.Sig125_f1_jerDown.Add(self.Sig125_APV_f1_jerDown)

		self.Sig125_p7_w_jesUp.Add(self.Sig125_APV_p7_w_jesUp)
		self.Sig125_f7_w_jesUp.Add(self.Sig125_APV_f7_w_jesUp)
		self.Sig125_p1_jesUp.Add(self.Sig125_APV_p1_jesUp)
		self.Sig125_f1_jesUp.Add(self.Sig125_APV_f1_jesUp)
		
		self.Sig125_p7_w_jesDown.Add(self.Sig125_APV_p7_w_jesDown)
		self.Sig125_f7_w_jesDown.Add(self.Sig125_APV_f7_w_jesDown)
		self.Sig125_p1_jesDown.Add(self.Sig125_APV_p1_jesDown)
		self.Sig125_f1_jesDown.Add(self.Sig125_APV_f1_jesDown)

		self.Sig150_p7_w.Add(self.Sig150_APV_p7_w)
		self.Sig150_f7_w.Add(self.Sig150_APV_f7_w)
		self.Sig150_p1.Add(self.Sig150_APV_p1)
		self.Sig150_f1.Add(self.Sig150_APV_f1)
		
		self.Sig150_p7_w_puUp.Add(self.Sig150_APV_p7_w_puUp)
		self.Sig150_f7_w_puUp.Add(self.Sig150_APV_f7_w_puUp)
		self.Sig150_p1_puUp.Add(self.Sig150_APV_p1_puUp)
		self.Sig150_f1_puUp.Add(self.Sig150_APV_f1_puUp)
		
		self.Sig150_p7_w_puDown.Add(self.Sig150_APV_p7_w_puDown)
		self.Sig150_f7_w_puDown.Add(self.Sig150_APV_f7_w_puDown)
		self.Sig150_p1_puDown.Add(self.Sig150_APV_p1_puDown)
		self.Sig150_f1_puDown.Add(self.Sig150_APV_f1_puDown)
		
		self.Sig150_p7_w_jerUp.Add(self.Sig150_APV_p7_w_jerUp)
		self.Sig150_f7_w_jerUp.Add(self.Sig150_APV_f7_w_jerUp)
		self.Sig150_p1_jerUp.Add(self.Sig150_APV_p1_jerUp)
		self.Sig150_f1_jerUp.Add(self.Sig150_APV_f1_jerUp)
		
		self.Sig150_p7_w_jerDown.Add(self.Sig150_APV_p7_w_jerDown)
		self.Sig150_f7_w_jerDown.Add(self.Sig150_APV_f7_w_jerDown)
		self.Sig150_p1_jerDown.Add(self.Sig150_APV_p1_jerDown)
		self.Sig150_f1_jerDown.Add(self.Sig150_APV_f1_jerDown)

		self.Sig150_p7_w_jesUp.Add(self.Sig150_APV_p7_w_jesUp)
		self.Sig150_f7_w_jesUp.Add(self.Sig150_APV_f7_w_jesUp)
		self.Sig150_p1_jesUp.Add(self.Sig150_APV_p1_jesUp)
		self.Sig150_f1_jesUp.Add(self.Sig150_APV_f1_jesUp)
		
		self.Sig150_p7_w_jesDown.Add(self.Sig150_APV_p7_w_jesDown)
		self.Sig150_f7_w_jesDown.Add(self.Sig150_APV_f7_w_jesDown)
		self.Sig150_p1_jesDown.Add(self.Sig150_APV_p1_jesDown)
		self.Sig150_f1_jesDown.Add(self.Sig150_APV_f1_jesDown)

		ofile.WriteObject(self.Sig10_p7_w, "Sig10_pass_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig10_f7_w, "Sig10_fail_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig10_p1, "Sig10_pass_soft")
		ofile.WriteObject(self.Sig10_f1, "Sig10_fail_soft")
		
		ofile.WriteObject(self.Sig10_p7_w_puUp, "Sig10_pass_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig10_f7_w_puUp, "Sig10_fail_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig10_p1_puUp, "Sig10_pass_soft_puUp")
		ofile.WriteObject(self.Sig10_f1_puUp, "Sig10_fail_soft_puUp")

		ofile.WriteObject(self.Sig10_p7_w_puDown, "Sig10_pass_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig10_f7_w_puDown, "Sig10_fail_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig10_p1_puDown, "Sig10_pass_soft_puDown")
		ofile.WriteObject(self.Sig10_f1_puDown, "Sig10_fail_soft_puDown")
		
		ofile.WriteObject(self.Sig10_p7_w_jerUp, "Sig10_pass_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig10_f7_w_jerUp, "Sig10_fail_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig10_p1_jerUp, "Sig10_pass_soft_jerUp")
		ofile.WriteObject(self.Sig10_f1_jerUp, "Sig10_fail_soft_jerUp")

		ofile.WriteObject(self.Sig10_p7_w_jerDown, "Sig10_pass_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig10_f7_w_jerDown, "Sig10_fail_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig10_p1_jerDown, "Sig10_pass_soft_jerDown")
		ofile.WriteObject(self.Sig10_f1_jerDown, "Sig10_fail_soft_jerDown")
		
		ofile.WriteObject(self.Sig10_p7_w_jesUp, "Sig10_pass_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig10_f7_w_jesUp, "Sig10_fail_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig10_p1_jesUp, "Sig10_pass_soft_jesUp")
		ofile.WriteObject(self.Sig10_f1_jesUp, "Sig10_fail_soft_jesUp")

		ofile.WriteObject(self.Sig10_p7_w_jesDown, "Sig10_pass_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig10_f7_w_jesDown, "Sig10_fail_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig10_p1_jesDown, "Sig10_pass_soft_jesDown")
		ofile.WriteObject(self.Sig10_f1_jesDown, "Sig10_fail_soft_jesDown")


		ofile.WriteObject(self.Sig20_p7_w, "Sig20_pass_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig20_f7_w, "Sig20_fail_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig20_p1, "Sig20_pass_soft")
		ofile.WriteObject(self.Sig20_f1, "Sig20_fail_soft")
		
		ofile.WriteObject(self.Sig20_p7_w_puUp, "Sig20_pass_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig20_f7_w_puUp, "Sig20_fail_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig20_p1_puUp, "Sig20_pass_soft_puUp")
		ofile.WriteObject(self.Sig20_f1_puUp, "Sig20_fail_soft_puUp")

		ofile.WriteObject(self.Sig20_p7_w_puDown, "Sig20_pass_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig20_f7_w_puDown, "Sig20_fail_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig20_p1_puDown, "Sig20_pass_soft_puDown")
		ofile.WriteObject(self.Sig20_f1_puDown, "Sig20_fail_soft_puDown")
		
		ofile.WriteObject(self.Sig20_p7_w_jerUp, "Sig20_pass_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig20_f7_w_jerUp, "Sig20_fail_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig20_p1_jerUp, "Sig20_pass_soft_jerUp")
		ofile.WriteObject(self.Sig20_f1_jerUp, "Sig20_fail_soft_jerUp")

		ofile.WriteObject(self.Sig20_p7_w_jerDown, "Sig20_pass_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig20_f7_w_jerDown, "Sig20_fail_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig20_p1_jerDown, "Sig20_pass_soft_jerDown")
		ofile.WriteObject(self.Sig20_f1_jerDown, "Sig20_fail_soft_jerDown")
		
		ofile.WriteObject(self.Sig20_p7_w_jesUp, "Sig20_pass_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig20_f7_w_jesUp, "Sig20_fail_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig20_p1_jesUp, "Sig20_pass_soft_jesUp")
		ofile.WriteObject(self.Sig20_f1_jesUp, "Sig20_fail_soft_jesUp")

		ofile.WriteObject(self.Sig20_p7_w_jesDown, "Sig20_pass_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig20_f7_w_jesDown, "Sig20_fail_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig20_p1_jesDown, "Sig20_pass_soft_jesDown")
		ofile.WriteObject(self.Sig20_f1_jesDown, "Sig20_fail_soft_jesDown")

		ofile.WriteObject(self.Sig25_p7_w, "Sig25_pass_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig25_f7_w, "Sig25_fail_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig25_p1, "Sig25_pass_soft")
		ofile.WriteObject(self.Sig25_f1, "Sig25_fail_soft")
		
		ofile.WriteObject(self.Sig25_p7_w_puUp, "Sig25_pass_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig25_f7_w_puUp, "Sig25_fail_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig25_p1_puUp, "Sig25_pass_soft_puUp")
		ofile.WriteObject(self.Sig25_f1_puUp, "Sig25_fail_soft_puUp")

		ofile.WriteObject(self.Sig25_p7_w_puDown, "Sig25_pass_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig25_f7_w_puDown, "Sig25_fail_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig25_p1_puDown, "Sig25_pass_soft_puDown")
		ofile.WriteObject(self.Sig25_f1_puDown, "Sig25_fail_soft_puDown")
		
		ofile.WriteObject(self.Sig25_p7_w_jerUp, "Sig25_pass_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig25_f7_w_jerUp, "Sig25_fail_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig25_p1_jerUp, "Sig25_pass_soft_jerUp")
		ofile.WriteObject(self.Sig25_f1_jerUp, "Sig25_fail_soft_jerUp")

		ofile.WriteObject(self.Sig25_p7_w_jerDown, "Sig25_pass_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig25_f7_w_jerDown, "Sig25_fail_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig25_p1_jerDown, "Sig25_pass_soft_jerDown")
		ofile.WriteObject(self.Sig25_f1_jerDown, "Sig25_fail_soft_jerDown")
		
		ofile.WriteObject(self.Sig25_p7_w_jesUp, "Sig25_pass_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig25_f7_w_jesUp, "Sig25_fail_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig25_p1_jesUp, "Sig25_pass_soft_jesUp")
		ofile.WriteObject(self.Sig25_f1_jesUp, "Sig25_fail_soft_jesUp")

		ofile.WriteObject(self.Sig25_p7_w_jesDown, "Sig25_pass_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig25_f7_w_jesDown, "Sig25_fail_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig25_p1_jesDown, "Sig25_pass_soft_jesDown")
		ofile.WriteObject(self.Sig25_f1_jesDown, "Sig25_fail_soft_jesDown")

		ofile.WriteObject(self.Sig50_p7_w, "Sig50_pass_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig50_f7_w, "Sig50_fail_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig50_p1, "Sig50_pass_soft")
		ofile.WriteObject(self.Sig50_f1, "Sig50_fail_soft")
		
		ofile.WriteObject(self.Sig50_p7_w_puUp, "Sig50_pass_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig50_f7_w_puUp, "Sig50_fail_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig50_p1_puUp, "Sig50_pass_soft_puUp")
		ofile.WriteObject(self.Sig50_f1_puUp, "Sig50_fail_soft_puUp")

		ofile.WriteObject(self.Sig50_p7_w_puDown, "Sig50_pass_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig50_f7_w_puDown, "Sig50_fail_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig50_p1_puDown, "Sig50_pass_soft_puDown")
		ofile.WriteObject(self.Sig50_f1_puDown, "Sig50_fail_soft_puDown")
		
		ofile.WriteObject(self.Sig50_p7_w_jerUp, "Sig50_pass_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig50_f7_w_jerUp, "Sig50_fail_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig50_p1_jerUp, "Sig50_pass_soft_jerUp")
		ofile.WriteObject(self.Sig50_f1_jerUp, "Sig50_fail_soft_jerUp")

		ofile.WriteObject(self.Sig50_p7_w_jerDown, "Sig50_pass_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig50_f7_w_jerDown, "Sig50_fail_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig50_p1_jerDown, "Sig50_pass_soft_jerDown")
		ofile.WriteObject(self.Sig50_f1_jerDown, "Sig50_fail_soft_jerDown")
		
		ofile.WriteObject(self.Sig50_p7_w_jesUp, "Sig50_pass_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig50_f7_w_jesUp, "Sig50_fail_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig50_p1_jesUp, "Sig50_pass_soft_jesUp")
		ofile.WriteObject(self.Sig50_f1_jesUp, "Sig50_fail_soft_jesUp")

		ofile.WriteObject(self.Sig50_p7_w_jesDown, "Sig50_pass_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig50_f7_w_jesDown, "Sig50_fail_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig50_p1_jesDown, "Sig50_pass_soft_jesDown")
		ofile.WriteObject(self.Sig50_f1_jesDown, "Sig50_fail_soft_jesDown")

		ofile.WriteObject(self.Sig75_p7_w, "Sig75_pass_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig75_f7_w, "Sig75_fail_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig75_p1, "Sig75_pass_soft")
		ofile.WriteObject(self.Sig75_f1, "Sig75_fail_soft")
		
		ofile.WriteObject(self.Sig75_p7_w_puUp, "Sig75_pass_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig75_f7_w_puUp, "Sig75_fail_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig75_p1_puUp, "Sig75_pass_soft_puUp")
		ofile.WriteObject(self.Sig75_f1_puUp, "Sig75_fail_soft_puUp")

		ofile.WriteObject(self.Sig75_p7_w_puDown, "Sig75_pass_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig75_f7_w_puDown, "Sig75_fail_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig75_p1_puDown, "Sig75_pass_soft_puDown")
		ofile.WriteObject(self.Sig75_f1_puDown, "Sig75_fail_soft_puDown")
		
		ofile.WriteObject(self.Sig75_p7_w_jerUp, "Sig75_pass_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig75_f7_w_jerUp, "Sig75_fail_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig75_p1_jerUp, "Sig75_pass_soft_jerUp")
		ofile.WriteObject(self.Sig75_f1_jerUp, "Sig75_fail_soft_jerUp")

		ofile.WriteObject(self.Sig75_p7_w_jerDown, "Sig75_pass_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig75_f7_w_jerDown, "Sig75_fail_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig75_p1_jerDown, "Sig75_pass_soft_jerDown")
		ofile.WriteObject(self.Sig75_f1_jerDown, "Sig75_fail_soft_jerDown")
		
		ofile.WriteObject(self.Sig75_p7_w_jesUp, "Sig75_pass_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig75_f7_w_jesUp, "Sig75_fail_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig75_p1_jesUp, "Sig75_pass_soft_jesUp")
		ofile.WriteObject(self.Sig75_f1_jesUp, "Sig75_fail_soft_jesUp")

		ofile.WriteObject(self.Sig75_p7_w_jesDown, "Sig75_pass_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig75_f7_w_jesDown, "Sig75_fail_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig75_p1_jesDown, "Sig75_pass_soft_jesDown")
		ofile.WriteObject(self.Sig75_f1_jesDown, "Sig75_fail_soft_jesDown")

		ofile.WriteObject(self.Sig100_p7_w, "Sig100_pass_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig100_f7_w, "Sig100_fail_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig100_p1, "Sig100_pass_soft")
		ofile.WriteObject(self.Sig100_f1, "Sig100_fail_soft")
		
		ofile.WriteObject(self.Sig100_p7_w_puUp, "Sig100_pass_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig100_f7_w_puUp, "Sig100_fail_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig100_p1_puUp, "Sig100_pass_soft_puUp")
		ofile.WriteObject(self.Sig100_f1_puUp, "Sig100_fail_soft_puUp")

		ofile.WriteObject(self.Sig100_p7_w_puDown, "Sig100_pass_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig100_f7_w_puDown, "Sig100_fail_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig100_p1_puDown, "Sig100_pass_soft_puDown")
		ofile.WriteObject(self.Sig100_f1_puDown, "Sig100_fail_soft_puDown")
		
		ofile.WriteObject(self.Sig100_p7_w_jerUp, "Sig100_pass_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig100_f7_w_jerUp, "Sig100_fail_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig100_p1_jerUp, "Sig100_pass_soft_jerUp")
		ofile.WriteObject(self.Sig100_f1_jerUp, "Sig100_fail_soft_jerUp")

		ofile.WriteObject(self.Sig100_p7_w_jerDown, "Sig100_pass_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig100_f7_w_jerDown, "Sig100_fail_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig100_p1_jerDown, "Sig100_pass_soft_jerDown")
		ofile.WriteObject(self.Sig100_f1_jerDown, "Sig100_fail_soft_jerDown")
		
		ofile.WriteObject(self.Sig100_p7_w_jesUp, "Sig100_pass_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig100_f7_w_jesUp, "Sig100_fail_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig100_p1_jesUp, "Sig100_pass_soft_jesUp")
		ofile.WriteObject(self.Sig100_f1_jesUp, "Sig100_fail_soft_jesUp")

		ofile.WriteObject(self.Sig100_p7_w_jesDown, "Sig100_pass_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig100_f7_w_jesDown, "Sig100_fail_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig100_p1_jesDown, "Sig100_pass_soft_jesDown")
		ofile.WriteObject(self.Sig100_f1_jesDown, "Sig100_fail_soft_jesDown")

		ofile.WriteObject(self.Sig125_p7_w, "Sig125_pass_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig125_f7_w, "Sig125_fail_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig125_p1, "Sig125_pass_soft")
		ofile.WriteObject(self.Sig125_f1, "Sig125_fail_soft")
		
		ofile.WriteObject(self.Sig125_p7_w_puUp, "Sig125_pass_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig125_f7_w_puUp, "Sig125_fail_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig125_p1_puUp, "Sig125_pass_soft_puUp")
		ofile.WriteObject(self.Sig125_f1_puUp, "Sig125_fail_soft_puUp")

		ofile.WriteObject(self.Sig125_p7_w_puDown, "Sig125_pass_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig125_f7_w_puDown, "Sig125_fail_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig125_p1_puDown, "Sig125_pass_soft_puDown")
		ofile.WriteObject(self.Sig125_f1_puDown, "Sig125_fail_soft_puDown")
		
		ofile.WriteObject(self.Sig125_p7_w_jerUp, "Sig125_pass_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig125_f7_w_jerUp, "Sig125_fail_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig125_p1_jerUp, "Sig125_pass_soft_jerUp")
		ofile.WriteObject(self.Sig125_f1_jerUp, "Sig125_fail_soft_jerUp")

		ofile.WriteObject(self.Sig125_p7_w_jerDown, "Sig125_pass_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig125_f7_w_jerDown, "Sig125_fail_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig125_p1_jerDown, "Sig125_pass_soft_jerDown")
		ofile.WriteObject(self.Sig125_f1_jerDown, "Sig125_fail_soft_jerDown")
		
		ofile.WriteObject(self.Sig125_p7_w_jesUp, "Sig125_pass_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig125_f7_w_jesUp, "Sig125_fail_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig125_p1_jesUp, "Sig125_pass_soft_jesUp")
		ofile.WriteObject(self.Sig125_f1_jesUp, "Sig125_fail_soft_jesUp")

		ofile.WriteObject(self.Sig125_p7_w_jesDown, "Sig125_pass_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig125_f7_w_jesDown, "Sig125_fail_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig125_p1_jesDown, "Sig125_pass_soft_jesDown")
		ofile.WriteObject(self.Sig125_f1_jesDown, "Sig125_fail_soft_jesDown")

		ofile.WriteObject(self.Sig150_p7_w, "Sig150_pass_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig150_f7_w, "Sig150_fail_jet_pt_soft_wide11")
		ofile.WriteObject(self.Sig150_p1, "Sig150_pass_soft")
		ofile.WriteObject(self.Sig150_f1, "Sig150_fail_soft")
		
		ofile.WriteObject(self.Sig150_p7_w_puUp, "Sig150_pass_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig150_f7_w_puUp, "Sig150_fail_jet_pt_soft_wide11_puUp")
		ofile.WriteObject(self.Sig150_p1_puUp, "Sig150_pass_soft_puUp")
		ofile.WriteObject(self.Sig150_f1_puUp, "Sig150_fail_soft_puUp")

		ofile.WriteObject(self.Sig150_p7_w_puDown, "Sig150_pass_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig150_f7_w_puDown, "Sig150_fail_jet_pt_soft_wide11_puDown")
		ofile.WriteObject(self.Sig150_p1_puDown, "Sig150_pass_soft_puDown")
		ofile.WriteObject(self.Sig150_f1_puDown, "Sig150_fail_soft_puDown")
		
		ofile.WriteObject(self.Sig150_p7_w_jerUp, "Sig150_pass_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig150_f7_w_jerUp, "Sig150_fail_jet_pt_soft_wide11_jerUp")
		ofile.WriteObject(self.Sig150_p1_jerUp, "Sig150_pass_soft_jerUp")
		ofile.WriteObject(self.Sig150_f1_jerUp, "Sig150_fail_soft_jerUp")

		ofile.WriteObject(self.Sig150_p7_w_jerDown, "Sig150_pass_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig150_f7_w_jerDown, "Sig150_fail_jet_pt_soft_wide11_jerDown")
		ofile.WriteObject(self.Sig150_p1_jerDown, "Sig150_pass_soft_jerDown")
		ofile.WriteObject(self.Sig150_f1_jerDown, "Sig150_fail_soft_jerDown")
		
		ofile.WriteObject(self.Sig150_p7_w_jesUp, "Sig150_pass_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig150_f7_w_jesUp, "Sig150_fail_jet_pt_soft_wide11_jesUp")
		ofile.WriteObject(self.Sig150_p1_jesUp, "Sig150_pass_soft_jesUp")
		ofile.WriteObject(self.Sig150_f1_jesUp, "Sig150_fail_soft_jesUp")

		ofile.WriteObject(self.Sig150_p7_w_jesDown, "Sig150_pass_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig150_f7_w_jesDown, "Sig150_fail_jet_pt_soft_wide11_jesDown")
		ofile.WriteObject(self.Sig150_p1_jesDown, "Sig150_pass_soft_jesDown")
		ofile.WriteObject(self.Sig150_f1_jesDown, "Sig150_fail_soft_jesDown")







		

                ofile.Write()
