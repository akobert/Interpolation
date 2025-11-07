import ROOT
from ROOT import *
import numpy as np
import scipy.interpolate as sci

#pT = {}
#pT[2016] = [200, 240, 275, 330, 700]
#pT[2017] = [220, 260, 300, 360, 700]
#pT[2017] = [120, 160, 200, 255, 700]
    
def get_interp_pair(mass, mass_existing):
	'''Determines the two existing signals between which to interpolate'''
        m1 = None
        m2 = None
        for m in mass_existing:
        	if m <= mass:
                	m1 = m
            	else:
                	m2 = m
	                break
        return m1, m2

def Generator(mass, year, pf, tag=""): # tag is syst tag if applicable, pf is "pass" or "fail"
	

	return hist

def ratio_gen():
	# Dict containing Generated/Interpolated Integral ratios from comparison interpolations for each sig mass and pT bin 
	ratio = {}
	
	ratio[2016] = {}
	ratio[2016]["pass"] = {}
	ratio[2016]["pass"][10] = {}
	ratio[2016]["pass"][20] = {}
	ratio[2016]["pass"][25] = {}
	ratio[2016]["pass"][50] = {}
	ratio[2016]["pass"][75] = {}
	ratio[2016]["pass"][100] = {}
	ratio[2016]["pass"][125] = {}
	ratio[2016]["pass"][150] = {}
	ratio[2016]["fail"] = {}
	ratio[2016]["fail"][10] = {}
	ratio[2016]["fail"][20] = {}
	ratio[2016]["fail"][25] = {}
	ratio[2016]["fail"][50] = {}
	ratio[2016]["fail"][75] = {}
	ratio[2016]["fail"][100] = {}
	ratio[2016]["fail"][125] = {}
	ratio[2016]["fail"][150] = {}
	
	ratio[2017] = {}
	ratio[2017]["pass"] = {}
	ratio[2017]["pass"][10] = {}
	ratio[2017]["pass"][20] = {}
	ratio[2017]["pass"][25] = {}
	ratio[2017]["pass"][50] = {}
	ratio[2017]["pass"][75] = {}
	ratio[2017]["pass"][100] = {}
	ratio[2017]["pass"][125] = {}
	ratio[2017]["pass"][150] = {}
	ratio[2017]["fail"] = {}
	ratio[2017]["fail"][10] = {}
	ratio[2017]["fail"][20] = {}
	ratio[2017]["fail"][25] = {}
	ratio[2017]["fail"][50] = {}
	ratio[2017]["fail"][75] = {}
	ratio[2017]["fail"][100] = {}
	ratio[2017]["fail"][125] = {}
	ratio[2017]["fail"][150] = {}

	ratio[2018] = {}
	ratio[2018]["pass"] = {}
	ratio[2018]["pass"][10] = {}
	ratio[2018]["pass"][20] = {}
	ratio[2018]["pass"][25] = {}
	ratio[2018]["pass"][50] = {}
	ratio[2018]["pass"][75] = {}
	ratio[2018]["pass"][100] = {}
	ratio[2018]["pass"][125] = {}
	ratio[2018]["pass"][150] = {}
	ratio[2018]["fail"] = {}
	ratio[2018]["fail"][10] = {}
	ratio[2018]["fail"][20] = {}
	ratio[2018]["fail"][25] = {}
	ratio[2018]["fail"][50] = {}
	ratio[2018]["fail"][75] = {}
	ratio[2018]["fail"][100] = {}
	ratio[2018]["fail"][125] = {}
	ratio[2018]["fail"][150] = {}

	# Bin #2 is first pT bin containing events, bins with 0 or no events, set to 1 (10 and 150 GeV set to 1)
	ratio[2016]["pass"][10][2] = 1
	ratio[2016]["pass"][10][3] = 1
	ratio[2016]["pass"][10][4] = 1
	ratio[2016]["pass"][10][5] = 1
	ratio[2016]["pass"][10][6] = 1
	ratio[2016]["pass"][10][7] = 1
	
	ratio[2016]["fail"][10][2] = 1
	ratio[2016]["fail"][10][3] = 1
	ratio[2016]["fail"][10][4] = 1
	ratio[2016]["fail"][10][5] = 1
	ratio[2016]["fail"][10][6] = 1
	ratio[2016]["fail"][10][7] = 1
	
	ratio[2016]["pass"][20][2] = 1.28262977126
	ratio[2016]["pass"][20][3] = 1.17925919721
	ratio[2016]["pass"][20][4] = 1.05633568549
	ratio[2016]["pass"][20][5] = 1.30974449417
	ratio[2016]["pass"][20][6] = 1.60151125697
	ratio[2016]["pass"][20][7] = 1
	
	ratio[2016]["fail"][20][2] = 0.977726939322
	ratio[2016]["fail"][20][3] = 0.922520434912
	ratio[2016]["fail"][20][4] = 0.932871932488
	ratio[2016]["fail"][20][5] = 0.955823430554
	ratio[2016]["fail"][20][6] = 1.74023136781
	ratio[2016]["fail"][20][7] = 1
	
	ratio[2016]["pass"][25][2] = 0.90553138235
	ratio[2016]["pass"][25][3] = 1.03092156368
	ratio[2016]["pass"][25][4] = 1.1543604145
	ratio[2016]["pass"][25][5] = 0.98166688812
	ratio[2016]["pass"][25][6] = 1
	ratio[2016]["pass"][25][7] = 1
	
	ratio[2016]["fail"][25][2] = 0.921268059122
	ratio[2016]["fail"][25][3] = 1.00434532065
	ratio[2016]["fail"][25][4] = 0.939396975733
	ratio[2016]["fail"][25][5] = 0.943486362421
	ratio[2016]["fail"][25][6] = 1
	ratio[2016]["fail"][25][7] = 1
	
	ratio[2016]["pass"][50][2] = 1.03578513592
	ratio[2016]["pass"][50][3] = 1.04531203185
	ratio[2016]["pass"][50][4] = 0.967814745325
	ratio[2016]["pass"][50][5] = 1.00775590129
	ratio[2016]["pass"][50][6] = 1
	ratio[2016]["pass"][50][7] = 1
	
	ratio[2016]["fail"][50][2] = 1.15540005913
	ratio[2016]["fail"][50][3] = 1.07307303255
	ratio[2016]["fail"][50][4] = 1.05969080977
	ratio[2016]["fail"][50][5] = 1.01413386023
	ratio[2016]["fail"][50][6] = 1
	ratio[2016]["fail"][50][7] = 1
	
	ratio[2016]["pass"][75][2] = 1.57642492086
	ratio[2016]["pass"][75][3] = 1.36915928063
	ratio[2016]["pass"][75][4] = 1.11592127861
	ratio[2016]["pass"][75][5] = 1.08072950692
	ratio[2016]["pass"][75][6] = 1.03999567478
	ratio[2016]["pass"][75][7] = 1
	
	ratio[2016]["fail"][75][2] = 0.933463074542
	ratio[2016]["fail"][75][3] = 1.01101734775
	ratio[2016]["fail"][75][4] = 0.933361294264
	ratio[2016]["fail"][75][5] = 0.839390538212
	ratio[2016]["fail"][75][6] = 1.03995674788
	ratio[2016]["fail"][75][7] = 1
	
	ratio[2016]["pass"][100][2] = 0.585242108185
	ratio[2016]["pass"][100][3] = 0.853510253485
	ratio[2016]["pass"][100][4] = 0.958860448091
	ratio[2016]["pass"][100][5] = 1.28663653478
	ratio[2016]["pass"][100][6] = 1
	ratio[2016]["pass"][100][7] = 1
	
	ratio[2016]["fail"][100][2] = 1.10634358136
	ratio[2016]["fail"][100][3] = 1.08611167683
	ratio[2016]["fail"][100][4] = 1.01771820119
	ratio[2016]["fail"][100][5] = 1.08829229786
	ratio[2016]["fail"][100][6] = 1
	ratio[2016]["fail"][100][7] = 1
	
	ratio[2016]["pass"][125][2] = 0.959805955018
	ratio[2016]["pass"][125][3] = 0.662231605522
	ratio[2016]["pass"][125][4] = 0.877827797792
	ratio[2016]["pass"][125][5] = 0.999340483828
	ratio[2016]["pass"][125][6] = 1.21
	ratio[2016]["pass"][125][7] = 1
	
	ratio[2016]["fail"][125][2] = 0.952555221785
	ratio[2016]["fail"][125][3] = 0.917828469124
	ratio[2016]["fail"][125][4] = 1.01303350803
	ratio[2016]["fail"][125][5] = 0.906395069323
	ratio[2016]["fail"][125][6] = 1.21379185421
	ratio[2016]["fail"][125][7] = 1
	
	ratio[2016]["pass"][150][2] = 1
	ratio[2016]["pass"][150][3] = 1
	ratio[2016]["pass"][150][4] = 1
	ratio[2016]["pass"][150][5] = 1
	ratio[2016]["pass"][150][6] = 1
	ratio[2016]["pass"][150][7] = 1
	
	ratio[2016]["fail"][150][2] = 1
	ratio[2016]["fail"][150][3] = 1
	ratio[2016]["fail"][150][4] = 1
	ratio[2016]["fail"][150][5] = 1
	ratio[2016]["fail"][150][6] = 1
	ratio[2016]["fail"][150][7] = 1
	
	ratio[2017]["pass"][10][2] = 1
	ratio[2017]["pass"][10][3] = 1
	ratio[2017]["pass"][10][4] = 1
	ratio[2017]["pass"][10][5] = 1
	ratio[2017]["pass"][10][6] = 1
	ratio[2017]["pass"][10][7] = 1
	
	ratio[2017]["fail"][10][2] = 1
	ratio[2017]["fail"][10][3] = 1
	ratio[2017]["fail"][10][4] = 1
	ratio[2017]["fail"][10][5] = 1
	ratio[2017]["fail"][10][6] = 1
	ratio[2017]["fail"][10][7] = 1

	ratio[2017]["pass"][20][2] = 1.7743370575
	ratio[2017]["pass"][20][3] = 1.61579655634
	ratio[2017]["pass"][20][4] = 2.32319186276
	ratio[2017]["pass"][20][5] = 1.93688109448
	ratio[2017]["pass"][20][6] = 3.56809196789
	ratio[2017]["pass"][20][7] = 1

	ratio[2017]["fail"][20][2] = 1.47724877998
	ratio[2017]["fail"][20][3] = 1.4920146307
	ratio[2017]["fail"][20][4] = 1.51855908774
	ratio[2017]["fail"][20][5] = 1.49452413562
	ratio[2017]["fail"][20][6] = 1.80104569088
	ratio[2017]["fail"][20][7] = 1
	
	ratio[2017]["pass"][25][2] = 0.740312637257
	ratio[2017]["pass"][25][3] = 0.787580018386
	ratio[2017]["pass"][25][4] = 0.636358850874
	ratio[2017]["pass"][25][5] = 0.815199923341
	ratio[2017]["pass"][25][6] = 1.43246125639
	ratio[2017]["pass"][25][7] = 1

	ratio[2017]["fail"][25][2] = 0.642607773704
	ratio[2017]["fail"][25][3] = 0.605757597214
	ratio[2017]["fail"][25][4] = 0.587700640462
	ratio[2017]["fail"][25][5] = 0.647819679779
	ratio[2017]["fail"][25][6] = 2.00975446491
	ratio[2017]["fail"][25][7] = 1
	
	ratio[2017]["pass"][50][2] = 1.0146407688
	ratio[2017]["pass"][50][3] = 1.35818827083
	ratio[2017]["pass"][50][4] = 2.38128074668
	ratio[2017]["pass"][50][5] = 1.282862466
	ratio[2017]["pass"][50][6] = 1.85
	ratio[2017]["pass"][50][7] = 1

	ratio[2017]["fail"][50][2] = 1.12326372569
	ratio[2017]["fail"][50][3] = 1.10928912527
	ratio[2017]["fail"][50][4] = 1.08890241088
	ratio[2017]["fail"][50][5] = 0.964468738853
	ratio[2017]["fail"][50][6] = 1.85110203083
	ratio[2017]["fail"][50][7] = 1

	ratio[2017]["pass"][75][2] = 1.3506025579
	ratio[2017]["pass"][75][3] = 1.19544868709
	ratio[2017]["pass"][75][4] = 1.64605654786
	ratio[2017]["pass"][75][5] = 1.25425419746
	ratio[2017]["pass"][75][6] = 0.899
	ratio[2017]["pass"][75][7] = 1.07

	ratio[2017]["fail"][75][2] = 0.993936422015
	ratio[2017]["fail"][75][3] = 1.04828838386
	ratio[2017]["fail"][75][4] = 0.935449387594
	ratio[2017]["fail"][75][5] = 0.894079041
	ratio[2017]["fail"][75][6] = 0.899574593831
	ratio[2017]["fail"][75][7] = 1.07364308769

	ratio[2017]["pass"][100][2] = 0.822787143229
	ratio[2017]["pass"][100][3] = 1.06890710135
	ratio[2017]["pass"][100][4] = 1.37841747081
	ratio[2017]["pass"][100][5] = 1.21759348604
	ratio[2017]["pass"][100][6] = 1.15975811908
	ratio[2017]["pass"][100][7] = 1

	ratio[2017]["fail"][100][2] = 0.964825426129
	ratio[2017]["fail"][100][3] = 0.927144367017
	ratio[2017]["fail"][100][4] = 1.08968215793
	ratio[2017]["fail"][100][5] = 1.01817997336
	ratio[2017]["fail"][100][6] = 1.13885249029
	ratio[2017]["fail"][100][7] = 1

	ratio[2017]["pass"][125][2] = 0.991790280699
	ratio[2017]["pass"][125][3] = 0.708424575159
	ratio[2017]["pass"][125][4] = 0.457924665161
	ratio[2017]["pass"][125][5] = 0.998433448638
	ratio[2017]["pass"][125][6] = 1.54
	ratio[2017]["pass"][125][7] = 2.64

	ratio[2017]["fail"][125][2] = 1.00586429608
	ratio[2017]["fail"][125][3] = 0.993058482673
	ratio[2017]["fail"][125][4] = 0.889467476264
	ratio[2017]["fail"][125][5] = 0.988957626957
	ratio[2017]["fail"][125][6] = 1.54226017232
	ratio[2017]["fail"][125][7] = 2.64598677248
	
	ratio[2017]["pass"][150][2] = 1
	ratio[2017]["pass"][150][3] = 1
	ratio[2017]["pass"][150][4] = 1
	ratio[2017]["pass"][150][5] = 1
	ratio[2017]["pass"][150][6] = 1
	ratio[2017]["pass"][150][7] = 1
	
	ratio[2017]["fail"][150][2] = 1
	ratio[2017]["fail"][150][3] = 1
	ratio[2017]["fail"][150][4] = 1
	ratio[2017]["fail"][150][5] = 1
	ratio[2017]["fail"][150][6] = 1
	ratio[2017]["fail"][150][7] = 1
	
	ratio[2018]["pass"][10][2] = 1
	ratio[2018]["pass"][10][3] = 1
	ratio[2018]["pass"][10][4] = 1
	ratio[2018]["pass"][10][5] = 1
	ratio[2018]["pass"][10][6] = 1
	ratio[2018]["pass"][10][7] = 1
	
	ratio[2018]["fail"][10][2] = 1
	ratio[2018]["fail"][10][3] = 1
	ratio[2018]["fail"][10][4] = 1
	ratio[2018]["fail"][10][5] = 1
	ratio[2018]["fail"][10][6] = 1
	ratio[2018]["fail"][10][7] = 1
	
	ratio[2018]["pass"][20][2] = 1.27472787681
	ratio[2018]["pass"][20][3] = 1.2522747808
	ratio[2018]["pass"][20][4] = 1.17066899559
	ratio[2018]["pass"][20][5] = 1.14406481533
	ratio[2018]["pass"][20][6] = 1.2
	ratio[2018]["pass"][20][7] = 1

	ratio[2018]["fail"][20][2] = 0.871109032004
	ratio[2018]["fail"][20][3] = 0.859790047996
	ratio[2018]["fail"][20][4] = 0.877263796501
	ratio[2018]["fail"][20][5] = 0.93789355676
	ratio[2018]["fail"][20][6] = 1.23132637345
	ratio[2018]["fail"][20][7] = 1

	ratio[2018]["pass"][25][2] = 1.02649015113
	ratio[2018]["pass"][25][3] = 0.970410011532
	ratio[2018]["pass"][25][4] = 1.03215069999
	ratio[2018]["pass"][25][5] = 1.04705317526
	ratio[2018]["pass"][25][6] = 1.94836545637
	ratio[2018]["pass"][25][7] = 1

	ratio[2018]["fail"][25][2] = 1.05462083748
	ratio[2018]["fail"][25][3] = 1.01233313908
	ratio[2018]["fail"][25][4] = 1.04899290323
	ratio[2018]["fail"][25][5] = 0.961913729901
	ratio[2018]["fail"][25][6] = 0.994585205921
	ratio[2018]["fail"][25][7] = 1

	ratio[2018]["pass"][50][2] = 1.18347527656
	ratio[2018]["pass"][50][3] = 1.38908160134
	ratio[2018]["pass"][50][4] = 1.1100846022
	ratio[2018]["pass"][50][5] = 0.952827360583
	ratio[2018]["pass"][50][6] = 0.935
	ratio[2018]["pass"][50][7] = 4.77

	ratio[2018]["fail"][50][2] = 1.28270370418
	ratio[2018]["fail"][50][3] = 1.31927222047
	ratio[2018]["fail"][50][4] = 1.15862008753
	ratio[2018]["fail"][50][5] = 0.97570035276
	ratio[2018]["fail"][50][6] = 0.935422324457
	ratio[2018]["fail"][50][7] = 4.77141618237

	ratio[2018]["pass"][75][2] = 0.524552616235
	ratio[2018]["pass"][75][3] = 0.475492258689
	ratio[2018]["pass"][75][4] = 0.841459718395
	ratio[2018]["pass"][75][5] = 1.1337555839
	ratio[2018]["pass"][75][6] = 2.03
	ratio[2018]["pass"][75][7] = 5.77

	ratio[2018]["fail"][75][2] = 0.904642752577
	ratio[2018]["fail"][75][3] = 0.796973435357
	ratio[2018]["fail"][75][4] = 0.807166071586
	ratio[2018]["fail"][75][5] = 0.889876764092
	ratio[2018]["fail"][75][6] = 2.03279893651
	ratio[2018]["fail"][75][7] = 5.77253115652

	ratio[2018]["pass"][100][2] = 0.711732840373
	ratio[2018]["pass"][100][3] = 0.854159862215
	ratio[2018]["pass"][100][4] = 0.472535150753
	ratio[2018]["pass"][100][5] = 0.965819792834
	ratio[2018]["pass"][100][6] = 3.88406594955
	ratio[2018]["pass"][100][7] = 1

	ratio[2018]["fail"][100][2] = 0.986246606785
	ratio[2018]["fail"][100][3] = 0.989820633363
	ratio[2018]["fail"][100][4] = 0.994253609161
	ratio[2018]["fail"][100][5] = 0.975267454978
	ratio[2018]["fail"][100][6] = 1.58619078014
	ratio[2018]["fail"][100][7] = 1

	ratio[2018]["pass"][125][2] = 1.23204036487
	ratio[2018]["pass"][125][3] = 0.847686519104
	ratio[2018]["pass"][125][4] = 0.874719001583
	ratio[2018]["pass"][125][5] = 0.680248194671
	ratio[2018]["pass"][125][6] = 3.34603843652
	ratio[2018]["pass"][125][7] = 1.5

	ratio[2018]["fail"][125][2] = 0.94237389666
	ratio[2018]["fail"][125][3] = 0.924576429194
	ratio[2018]["fail"][125][4] = 0.927480355842
	ratio[2018]["fail"][125][5] = 0.878338385897
	ratio[2018]["fail"][125][6] = 0.783328378036
	ratio[2018]["fail"][125][7] = 1.54578350131
	
	ratio[2018]["pass"][150][2] = 1
	ratio[2018]["pass"][150][3] = 1
	ratio[2018]["pass"][150][4] = 1
	ratio[2018]["pass"][150][5] = 1
	ratio[2018]["pass"][150][6] = 1
	ratio[2018]["pass"][150][7] = 1
	
	ratio[2018]["fail"][150][2] = 1
	ratio[2018]["fail"][150][3] = 1
	ratio[2018]["fail"][150][4] = 1
	ratio[2018]["fail"][150][5] = 1
	ratio[2018]["fail"][150][6] = 1
	ratio[2018]["fail"][150][7] = 1
	
	return ratio

def decay(x, x1, y1, x2, y2):
	print("x="+str(x)+" x1="+str(x1)+" y1="+str(y1)+" x2="+str(x2)+" y2="+str(y2))
	if y1 == 0: return 0
	b = (y2/y1)**(1/(x2-x1))
	a = y1/pow(b,x1)
	print("y2/y1="+str(y2/y1))
	print("a="+str(a)+" b="+str(b))
	return a*pow(b,x)

def Interpolator(mass, year, mass_existing, regenerate): # mass is sig to create, year is year
	if mass in mass_existing:
		print(str(mass)+" GeV signal already exists")
		return
	if mass <= 10 or mass >= 150:
		print(str(mass)+" GeV signal is outside pre-generated signals")
		return

	# Dict containing Generated/Interpolated Integral ratios from comparison interpolations (10 and 150 GeV set to 1)
	ratio = ratio_gen()
	
	
	
	ofile = ROOT.TFile('Output/SigFile_'+str(year)+'_'+str(mass)+'GeV.root', "RECREATE")
	
	taglist = ["", "_puUp", "_puDown", "_jerUp", "_jerDown", "_jesUp", "_jesDown"]
	for tag in taglist:
		for pf in ["pass", "fail"]:
			#name = "Sig"+str(mass)+"_"+str(pf)+"_jet_pt_soft_"
			name = "jet_pt_soft_"+str(pf)+"_"
	
			if str(year) == "2016" or str(year) == "2016APV" or str(year) == "2017":
				name += "wide11_wide"
			elif str(year) == "2018":
				name += "wide15_wide"
			name += str(tag)


			sigFile = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Input/SigFile_'+str(year)+'.root', 'read')
			mlow, mhigh = get_interp_pair(mass, mass_existing)

			# Number of bins separating peaks of mlow and mhigh
			step_sep = int((mhigh-mlow)/5)
			step_sep_low = int((mass-mlow)/5)
			step_sep_high = int((mhigh-mass)/5)
			#print("step_sep: "+str(step_sep))
			#print("step_sep_low: "+str(step_sep_low))
			#print("step_sep_high: "+str(step_sep_high))

			mlow_name = "Sig"+str(mlow)+"_"+str(pf)+"_jet_pt_soft_"
			mhigh_name = "Sig"+str(mhigh)+"_"+str(pf)+"_jet_pt_soft_"

			if str(year) == "2016" or str(year) == "2016APV" or str(year) == "2017":
				mlow_name += "wide11"
				mhigh_name += "wide11"
			elif str(year) == "2018":
				mlow_name += "wide15"
				mhigh_name += "wide15"
			mlow_name += str(tag)
			mhigh_name += str(tag)
		
			low = sigFile.Get(mlow_name)
			high = sigFile.Get(mhigh_name)

		
			hist = TH2F()
		
			if str(year) == "2016" or str(year) == "2016APV":
		      		hist = TH2F("jet_pt_soft_"+str(pf)+"_wide11_new", str(mass)+" GeV Interpolated Signal ("+str(pf)+") Jet pT vs. Softdrop Mass", 7, widebins11, 40, 0, 200)
			elif str(year) == "2017":
		      		hist = TH2F("jet_pt_soft_"+str(pf)+"_wide11_new", str(mass)+" GeV Interpolated Signal ("+str(pf)+") Jet pT vs. Softdrop Mass", 7, widebins11, 40, 0, 200)
			elif str(year) == "2018":
		      		hist = TH2F("jet_pt_soft_"+str(pf)+"_wide15_new", str(mass)+" GeV Interpolated Signal ("+str(pf)+") Jet pT vs. Softdrop Mass", 7, widebins15, 40, 0, 200)
				
			temp_hist = TH1F("temp", "Temporary Histogram", 40, 0, 200) # Temp hist to hold values, be normalized, then scaled
	
			envelope = int(mass/2)
			for i in range(2,8):	# pT bin (starts at 2 which is 120-160 in 2018)
				temp_hist.Reset() # Reset temp hist to hold values

				# Correction for given pT bin, extrapolated from cross-check
				corr = np.array([])
				norms = np.array([])
				known = [10, 20, 25, 50, 75, 100, 125, 150]
				for m in known:
					corr = np.append(corr, ratio[int(year)][pf][m][i])
			
#					norms = np.append(norms, sigFile.Get(mlow_name.replace("Sig"+str(mlow), "Sig"+str(m))).Integral(i,i,1,41))
				correction = sci.interp1d(known, corr, fill_value="extrapolate")
#				normalization = sci.interp1d(known, norms, kind="next")
#				print("Norms: "+str(norms))
#				print("Normalization: "+str(normalization(100))+" "+str(normalization(105))+" "+str(normalization(110))+" "+str(normalization(115))+" "+str(normalization(120))+" "+str(normalization(125))+" "+str(normalization(130)))

				# Find normalization rates so we interpolate between normalized hists, then scale to interpolated norm
				low_norm = low.Integral(i,i,1,41)	# Low point normalization rate for given pT bin
				high_norm = high.Integral(i,i,1,41)	# High point normalization rate for given pT bin
#				if regenerate: interp_norm = np.interp(mass, [mlow, mhigh], [low_norm, high_norm]) * correction(mass) # interpolated normalization rate with ratio correction from generated signal cross-check
#				else: interp_norm = np.interp(mass, [mlow, mhigh], [low_norm, high_norm]) # interpolated normalization rate
				interp_norm = np.interp(mass, [mlow, mhigh], [low_norm, high_norm]) # interpolated normalization rate
				#if tag == "" and regenerate: print("pT Bin ("+str(i)+"), low normalization: "+str(low_norm)+", high normalization: "+str(high_norm)+" interpolated normalization: "+str(np.interp(mass, [mlow, mhigh], [low_norm, high_norm]))+" normalization correction: "+str(correction(mass))+" interpolated normalization (corrected): "+str(interp_norm))
				if tag == "" and regenerate: print("pT Bin ("+str(i)+"), low normalization: "+str(low_norm)+", high normalization: "+str(high_norm)+" interpolated normalization: "+str(np.interp(mass, [mlow, mhigh], [low_norm, high_norm]))+" normalization correction: "+str(correction(mass))+" interpolated normalization (corrected): "+str(interp_norm))
				if tag == "" and not regenerate:  print("pT Bin ("+str(i)+"), low normalization: "+str(low_norm)+", high normalization: "+str(high_norm)+" interpolated normalization: "+str(np.interp(mass, [mlow, mhigh], [low_norm, high_norm])))
				#if tag == "" and not regenerate and mass>100:  print("pT Bin ("+str(i)+"), low normalization: "+str(low_norm)+", high normalization: "+str(high_norm)+" interpolated normalization: "+str(np.interp(mass, [mlow, mhigh], [low_norm, high_norm]))+" decayed normalization: "+str(decay(float(mass), float(mlow), low_norm, float(mhigh), high_norm)))

				#if mass > 100 and not regenerate: interp_norm = decay(float(mass), float(mlow), low_norm, float(mhigh), high_norm) # For high mass, use decayed normalization
				if mass > 115 and not regenerate: interp_norm = interp_norm * 1.14 # For high mass, normalization too low

				#print("ratio[mlow] = "+str(ratio[int(year)][pf][mlow][i])+" ratio[mhigh] = "+str(ratio[int(year)][pf][mhigh][i])+" ratio correction: "+str(np.interp(mass, [mlow, mhigh], [ratio[int(year)][pf][mlow][i], ratio[int(year)][pf][mhigh][i]])))
#				if low_norm == 0 or high_norm == 0: continue # If pT bin is empty, skip
				for j in range(1,41):	# mass bin 1-40
					# If closest generated mass point has 0 in a given bin, set 0 in interpolation (gets rid of low mass edge issues)
#					if step_sep_low <= step_sep_high and low.GetBinContent(i, j) < 0.0001:
#						hist.SetBinContent(i, j, 0)
#						continue
#					if step_sep_low > step_sep_high and high.GetBinContent(i, j) < 0.0001:
#						hist.SetBinContent(i, j, 0)
#						continue

					interp_point = 0
					# If low mass or high mass and within signal peak envelope interpolate diagonally
					if mass <= 50 or (mass>50 and (mass-j*5)<envelope):
						if low_norm == 0: low_point = 0
						else: low_point = low.GetBinContent(i, j-step_sep_low)/low_norm
						
						if high_norm == 0: high_point = 0
						else: high_point = high.GetBinContent(i, j+step_sep_high)/high_norm
						interp_point = np.interp(mass, [mlow, mhigh], [low_point, high_point]) # interpolate for a given mass
					# If high mass and outside signal peak interpolate directly, used for low mass edge effects peak
					else:
						if low_norm == 0: low_point = 0
						else: low_point = low.GetBinContent(i, j)/low_norm
						
						if high_norm == 0: high_point = 0
						else: high_point = high.GetBinContent(i, j)/high_norm
						interp_point = np.interp(mass, [mlow, mhigh], [low_point, high_point]) # interpolate for a given mass


					temp_hist.SetBinContent(j, interp_point)
					#hist.SetBinContent(i, j, interp_point)
					#print("Bin ("+str(i)+","+str(j)+"): "+str(interp_point))

				# For higher masses, interpolated norm is too high, scale to more quadratic normalization between points
				
				if temp_hist.Integral() != 0: temp_hist.Scale(1.0/temp_hist.Integral()) #Normalize temp_hist
				if regenerate: temp_hist.Scale(interp_norm * correction(mass)) # Scale temp hist to interpolated norm * correction
				else: temp_hist.Scale(interp_norm) # Scale temp hist to interpolated norm
				for j in range(1,41): hist.SetBinContent(i, j, temp_hist.GetBinContent(j)) # insert temp hist into 2D hist

			ohist = hist.Clone()
			ofile.WriteObject(ohist, name)


	return
