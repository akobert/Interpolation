import ROOT
from ROOT import *

def FindAndSetMax(*args):
	if len(args) == 1: args = args[0]
	maximum = 0.0
	for i in args:
		i.SetStats(0)
		t = i.GetMaximum()
		if t > maximum:
			maximum = t
	for j in args:
		j.GetYaxis().SetRangeUser(1,maximum*1.25)#should be 1.25 (below as well)
		j.SetLineWidth(2)
	return maximum*1.25

def GoodPlotFormat(H, *args): # Handy little script for color/line/fill/point/etc...
	try: H.SetStats(0)
	except: print " ------------ [  No stats box found!  ]"
	if args[0] == 'thickline':
		H.SetLineColor(args[1])
		H.SetLineWidth(2)
	if args[0] == 'thinline':
		H.SetLineColor(args[1])
		H.SetLineWidth(1)
		H.SetLineStyle(args[2])
	if args[0] == 'fill':
		H.SetLineColor(args[1])
		H.SetFillColor(args[2])
		H.SetFillStyle(args[3])
	if args[0] == 'markers':
		H.SetLineColor(args[1])
		H.SetMarkerColor(args[1])
		H.SetMarkerStyle(args[2])
	H.GetXaxis().SetTitleSize(0.04)

	if args[0] == 'dashed':
		H.SetLineColor(args[1])
		H.SetLineWidth(1)
		H.SetLineStyle(7)

if __name__ == "__main__":
    gROOT.SetBatch(True)
    ROOT.gStyle.SetOptStat(0)
    mass_generated = [15, 30, 35, 40, 45, 55, 60, 65, 70, 80, 85, 90, 95, 105, 110, 115, 120, 130, 135, 140, 145]
    mass_existing  = [10, 20, 25, 50, 75, 100, 125, 150]
    mass_all = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 135, 140, 145, 150]
    mass_regenerated  = [20, 25, 50, 75, 100, 125]

    from argparse import ArgumentParser
    parser = ArgumentParser()
    parser.add_argument('-y', type=str, dest='year',
                        action='store', default='2016',
                        help='Run 2 year')

    args = parser.parse_args()

    for m in mass_all:
        print("Plotting "+str(args.year)+" "+str(m)+"GeV Signal")
        if m in mass_existing: ifile = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Input/SigFile_'+str(args.year)+'.root', 'read')
        else: ifile = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Output/SigFile_'+str(args.year)+'_'+str(m)+'GeV.root', 'read')
	
	c1 = TCanvas()
	c1.cd()
#	for j in [i.GetName() for i in ifile.GetListOfKeys()]:
	for j in [i.GetName() for i in ifile.GetListOfKeys() if (m not in mass_existing or (('Sig'+str(m)+'_' in i.GetName()) and ('wide' in i.GetName())))]:
		hist = ifile.Get(j)
    #		hist.SetStat(0)
		hist.GetYaxis().SetTitle("Softdrop Mass")
		hist.GetXaxis().SetTitle("Jet pT")
		hist.Draw("COLZ")	
		c1.Print("./figures/"+str(args.year)+"/"+str(m)+"GeV/"+str(j)+".png")
		
		tag1 = ''
		if 'pu' in j:
			tag1 = '_pu'
		elif 'jer' in j:
			tag1 = '_jer'
		elif 'jes' in j:
			tag1 = '_jes'

		for k in range(0,4):
			proj_hist = hist.ProjectionY(str(j)+"_proj"+str(k), k+2,k+2)
			proj_hist.SetXTitle("Softdrop Mass")
			proj_hist.SetTitle(str(j)+" projection in pTbin"+str(k))
			proj_hist.Draw("hist")
			c1.Print("./figures/"+str(args.year)+"/"+str(m)+"GeV/ptbin"+str(k)+"/"+str(j)+"_proj"+str(k)+".png")
			if tag1 == '':
				print(str(j)+" pTbin #"+str(k)+" Integral="+str(proj_hist.Integral()))
		proj_hist = hist.ProjectionY()
		proj_hist.SetXTitle("Softdrop Mass")
		proj_hist.SetTitle(str(j)+" ProjectionY")
		proj_hist.Draw("hist")
		c1.Print("./figures/"+str(args.year)+"/"+str(m)+"GeV/"+str(j)+"_projectionY.png")
		if tag1 == '':
			print("Full Integral="+str(proj_hist.Integral()))
			
	c1.Close()


    # Interpolation example check
    print("Interpolation Check")
    c1 = TCanvas()
    c1.cd()
    L_example = ROOT.TLegend(0.7,0.7,0.88,0.88)
    L_example.SetFillColor(0)
    L_example.SetLineColor(0)

    files = {}
    hists = {}
    proj_hist = {}
    proj_hist_pT = {} # Holds individual slice projections
    proj_hist_pT[0] = {}
    proj_hist_pT[1] = {}
    proj_hist_pT[2] = {}
    proj_hist_pT[3] = {}

    for m in [50, 55, 60, 65, 70, 75]:
        if m in mass_existing: files[m] = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Input/SigFile_'+str(args.year)+'.root', 'read')
        else: files[m] = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Output/SigFile_'+str(args.year)+'_'+str(m)+'GeV.root', 'read')
#    for m in [50, 55, 60, 65, 70, 75]:
	if str(args.year) == "2018": 
	    print("Running 2018 Check")
	    wide = "wide15"
	else: wide = "wide11"

    hists[50] = files[50].Get("Sig"+str(50)+"_pass_jet_pt_soft_"+str(wide))
    hists[55] = files[55].Get("jet_pt_soft_pass_"+str(wide)+"_wide")
    hists[60] = files[60].Get("jet_pt_soft_pass_"+str(wide)+"_wide_puDown")
    hists[65] = files[65].Get("jet_pt_soft_pass_"+str(wide)+"_wide_puUp")
    hists[70] = files[70].Get("jet_pt_soft_pass_"+str(wide)+"_wide_jerDown")
    hists[75] = files[75].Get("Sig"+str(75)+"_pass_jet_pt_soft_"+str(wide))

    for m in [50, 55, 60, 65, 70, 75]:		
	print(m)
	proj_hist[m] = hists[m].ProjectionY(str(m)+"_proj")


    proj_hist[50].SetLineColor(kBlue)
    proj_hist[50].SetFillColor(kBlue)
    proj_hist[50].SetFillStyle(3001)
    proj_hist[55].SetLineColor(kViolet)
    proj_hist[55].SetFillColor(kViolet)
    proj_hist[55].SetFillStyle(3001)
    proj_hist[60].SetLineColor(kRed)
    proj_hist[60].SetFillColor(kRed)
    proj_hist[60].SetFillStyle(3001)
    proj_hist[65].SetLineColor(kGreen)
    proj_hist[65].SetFillColor(kGreen)
    proj_hist[65].SetFillStyle(3001)
    proj_hist[70].SetLineColor(kOrange)
    proj_hist[70].SetFillColor(kOrange)
    proj_hist[70].SetFillStyle(3001)
    proj_hist[75].SetLineColor(kBlack)
    proj_hist[75].SetFillColor(kBlack)
    proj_hist[75].SetFillStyle(3001)

    proj_hist[50].SetXTitle("Softdrop Mass")
    proj_hist[50].SetTitle(str(args.year)+" Interpolation Example")
    proj_hist[50].Draw("hist")
    proj_hist[55].Draw("hist same")
    proj_hist[60].Draw("hist same")
    proj_hist[65].Draw("hist same")
    proj_hist[70].Draw("hist same")
    proj_hist[75].Draw("hist same")
    L_example.AddEntry(proj_hist[50], "50GeV Sample", "L")
    L_example.AddEntry(proj_hist[55], "55GeV Sample", "L")
    L_example.AddEntry(proj_hist[60], "60GeV Sample", "L")
    L_example.AddEntry(proj_hist[65], "65GeV Sample", "L")
    L_example.AddEntry(proj_hist[70], "70GeV Sample", "L")
    L_example.AddEntry(proj_hist[75], "75GeV Sample", "L")
    L_example.Draw("same")
    c1.Print("./figures/"+str(args.year)+"/"+str(args.year)+"_example_projectionY.png")
			
    for k in range(0,4):
	proj_hist_pT[k][50] = hists[50].ProjectionY("50proj_"+str(k), k+2,k+2)
	proj_hist_pT[k][55] = hists[55].ProjectionY("55proj_"+str(k), k+2,k+2)
	proj_hist_pT[k][60] = hists[60].ProjectionY("60proj_"+str(k), k+2,k+2)
	proj_hist_pT[k][65] = hists[65].ProjectionY("65proj_"+str(k), k+2,k+2)
	proj_hist_pT[k][70] = hists[70].ProjectionY("70proj_"+str(k), k+2,k+2)
	proj_hist_pT[k][75] = hists[75].ProjectionY("75proj_"+str(k), k+2,k+2)
	proj_hist_pT[k][50].SetLineColor(kBlue)
	proj_hist_pT[k][50].SetFillColor(kBlue)
	proj_hist_pT[k][50].SetFillStyle(3001)
	proj_hist_pT[k][55].SetLineColor(kViolet)
	proj_hist_pT[k][55].SetFillColor(kViolet)
	proj_hist_pT[k][55].SetFillStyle(3001)
	proj_hist_pT[k][60].SetLineColor(kRed)
	proj_hist_pT[k][60].SetFillColor(kRed)
	proj_hist_pT[k][60].SetFillStyle(3001)
	proj_hist_pT[k][65].SetLineColor(kGreen)
	proj_hist_pT[k][65].SetFillColor(kGreen)
	proj_hist_pT[k][65].SetFillStyle(3001)
	proj_hist_pT[k][70].SetLineColor(kOrange)
	proj_hist_pT[k][70].SetFillColor(kOrange)
	proj_hist_pT[k][70].SetFillStyle(3001)
	proj_hist_pT[k][75].SetLineColor(kBlack)
	proj_hist_pT[k][75].SetFillColor(kBlack)
	proj_hist_pT[k][75].SetFillStyle(3001)
	proj_hist_pT[k][50].SetXTitle("Softdrop Mass")
	proj_hist_pT[k][50].SetTitle(str(args.year)+" Interpolation Example pTbin"+str(k))
	proj_hist_pT[k][50].Draw("hist")
	proj_hist_pT[k][55].Draw("same hist")
	proj_hist_pT[k][60].Draw("same hist")
	proj_hist_pT[k][65].Draw("same hist")
	proj_hist_pT[k][70].Draw("same hist")
	proj_hist_pT[k][75].Draw("same hist")
	L_example = ROOT.TLegend(0.7,0.7,0.88,0.88)
	L_example.AddEntry(proj_hist_pT[k][50], "50GeV Sample", "L")
	L_example.AddEntry(proj_hist_pT[k][55], "55GeV Sample", "L")
	L_example.AddEntry(proj_hist_pT[k][60], "60GeV Sample", "L")
	L_example.AddEntry(proj_hist_pT[k][65], "65GeV Sample", "L")
	L_example.AddEntry(proj_hist_pT[k][70], "70GeV Sample", "L")
	L_example.AddEntry(proj_hist_pT[k][75], "75GeV Sample", "L")
	L_example.Draw("same")
	c1.Print("./figures/"+str(args.year)+"/"+str(args.year)+"_example_projectionY_pTbin"+str(k)+".png")

    c1.Close()


#    for m in mass_existing:
#        print("Plotting "+str(args.year)+" "+str(m)+"GeV Signal")
#        ifile = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Input/SigFile_'+str(args.year)+'.root', 'read')
#	
#	c1 = TCanvas()
#	c1.cd()
#	for j in [i.GetName() for i in ifile.GetListOfKeys() if (('Sig'+str(m)+'_' in i.GetName()) and ('wide' in i.GetName()))]:
#		hist = ifile.Get(j)
#    #		hist.SetStat(0)
#		hist.GetYaxis().SetTitle("Softdrop Mass")
#		hist.GetXaxis().SetTitle("Jet pT")
#		hist.Draw("COLZ")	
#		c1.Print("./figures/"+str(args.year)+"/"+str(m)+"GeV/"+str(j)+".png")
#		
#		tag1 = ''
#		if 'pu' in j:
#			tag1 = '_pu'
#		elif 'jer' in j:
#			tag1 = '_jer'
#		elif 'jes' in j:
#			tag1 = '_jes'
#
#		for k in range(0,4):
#			proj_hist = hist.ProjectionY(str(j)+"_proj"+str(k), k+2,k+2)
#			proj_hist.SetXTitle("Softdrop Mass")
#			proj_hist.SetTitle(str(j)+" projection in pTbin"+str(k))
#			proj_hist.Draw("hist")
#			c1.Print("./figures/"+str(args.year)+"/"+str(m)+"GeV/ptbin"+str(k)+"/"+str(j)+"_proj"+str(k)+".png")
#			if tag1 == '':
#				print(str(j)+" pTbin #"+str(k)+" Integral="+str(proj_hist.Integral()))
#		proj_hist = hist.ProjectionY()
#		proj_hist.SetXTitle("Softdrop Mass")
#		proj_hist.SetTitle(str(j)+" ProjectionY")
#		proj_hist.Draw("hist")
#		c1.Print("./figures/"+str(args.year)+"/"+str(m)+"GeV/"+str(j)+"_projectionY.png")
			
#	c1.Close()

    for m in mass_regenerated:
        print("Plotting Regenerated "+str(args.year)+" "+str(m)+"GeV Signal")
        ifile = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Output/SigFile_'+str(args.year)+'_'+str(m)+'GeV.root', 'read')
	
	c1 = TCanvas()
	c1.cd()
	for j in [i.GetName() for i in ifile.GetListOfKeys()]:
		hist = ifile.Get(j)
    #		hist.SetStat(0)
		hist.GetYaxis().SetTitle("Softdrop Mass")
		hist.GetXaxis().SetTitle("Jet pT")
		hist.Draw("COLZ")	
		c1.Print("./figures/"+str(args.year)+"/regenerate/"+str(m)+"GeV/"+str(j)+".png")
		
		tag1 = ''
		if 'pu' in j:
			tag1 = '_pu'
		elif 'jer' in j:
			tag1 = '_jer'
		elif 'jes' in j:
			tag1 = '_jes'

		for k in range(0,4):
			proj_hist = hist.ProjectionY(str(j)+"_proj"+str(k), k+2,k+2)
			proj_hist.SetXTitle("Softdrop Mass")
			proj_hist.SetTitle(str(j)+" projection in pTbin"+str(k))
			proj_hist.Draw("hist")
			c1.Print("./figures/"+str(args.year)+"/regenerate/"+str(m)+"GeV/ptbin"+str(k)+"/"+str(j)+"_proj"+str(k)+".png")
			if tag1 == '':
				print(str(j)+" pTbin #"+str(k)+" Integral="+str(proj_hist.Integral()))
		proj_hist = hist.ProjectionY()
		proj_hist.SetXTitle("Softdrop Mass")
		proj_hist.SetTitle(str(j)+" ProjectionY")
		proj_hist.Draw("hist")
		c1.Print("./figures/"+str(args.year)+"/regenerate/"+str(m)+"GeV/"+str(j)+"_projectionY.png")
			
	c1.Close()
    
    # Comparison plots
    for m in mass_regenerated:
        print("Plotting Regenerated Comparison For "+str(args.year)+" "+str(m)+"GeV Signal")
        ifile1 = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Input/SigFile_'+str(args.year)+'.root', 'read')
        ifile2 = ROOT.TFile.Open('/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Output/SigFile_'+str(args.year)+'_'+str(m)+'GeV.root', 'read')
	
	c1 = TCanvas()
	c1.cd()
	for j in [i.GetName() for i in ifile1.GetListOfKeys() if (('Sig'+str(m)+'_' in i.GetName()) and ('wide' in i.GetName()))]:
		pf = 'pass'
		tag1 = ''
		tag2 = ''
		if 'pass' in j:
			pf = 'pass'
		elif 'fail' in j:
			pf = 'fail'
		if 'pu' in j:
			tag1 = '_pu'
		elif 'jer' in j:
			tag1 = '_jer'
		elif 'jes' in j:
			tag1 = '_jes'
		if 'Up' in j:
			tag2 = 'Up'
		elif 'Down' in j:
			tag2 = 'Down'

		name2 = ''
		if str(args.year) == '2016' or str(args.year) == '2017':
			name2 = 'jet_pt_soft_'+pf+'_wide11_wide'+tag1+tag2
		elif str(args.year) == '2018':
			name2 = 'jet_pt_soft_'+pf+'_wide15_wide'+tag1+tag2

		hist1 = ifile1.Get(j)
		hist2 = ifile2.Get(name2)

#		if tag1 == '':
#			print("For "+str(m)+"GeV "+str(pf)+" comparison:")
		for k in range(0,6):
			proj_hist1 = hist1.ProjectionY(str(j)+"_proj"+str(k), k+2,k+2)
			proj_hist1.SetXTitle("Softdrop Mass")
			proj_hist1.SetTitle(str(j)+" projection comparison in pTbin"+str(k))
			proj_hist1.SetLineColor(kBlue)
			proj_hist2 = hist2.ProjectionY(str(j)+"_proj"+str(k)+"_comp", k+2,k+2)
			proj_hist2.SetLineColor(kRed)
			proj_hist1.Draw("hist")
			proj_hist2.Draw("same hist")
			L = ROOT.TLegend(0.7,0.7,0.88,0.88)
			L.SetFillColor(0)
			L.SetLineColor(0)
			L.AddEntry(proj_hist1, "Generated Sample", "L")
			L.AddEntry(proj_hist2, "Interpolated Sample", "L")
			L.Draw("same")
			c1.Print("./figures/"+str(args.year)+"/comparison/"+str(m)+"GeV/ptbin"+str(k)+"/"+str(j)+"_proj"+str(k)+"_comparison.png")
		
			if tag1 == '' and proj_hist1.Integral() != 0 and proj_hist2.Integral() != 0:
				#print("pTbin #"+str(k)+" Generated/Interpolated Ratio = "+str(proj_hist1.Integral()/proj_hist2.Integral()))
				print("\tratio["+str(args.year)+"][\""+str(pf)+"\"]["+str(m)+"]["+str(k+2)+"] = "+str(proj_hist1.Integral()/proj_hist2.Integral()))
		proj_hist1 = hist1.ProjectionY()
		proj_hist1.SetXTitle("Softdrop Mass")
		proj_hist1.SetTitle(str(j)+" ProjectionY Comparison")
		proj_hist1.SetLineColor(kBlue)
		proj_hist2 = hist2.ProjectionY()
		proj_hist2.SetLineColor(kRed)
		FindAndSetMax(proj_hist1, proj_hist2)
		proj_hist1.Draw("hist")
		proj_hist2.Draw("same hist")
		L = ROOT.TLegend(0.7,0.7,0.88,0.88)
		L.SetFillColor(0)
		L.SetLineColor(0)
		L.AddEntry(proj_hist1, "Generated Sample", "L")
		L.AddEntry(proj_hist2, "Interpolated Sample", "L")
		L.Draw("same")
		c1.Print("./figures/"+str(args.year)+"/comparison/"+str(m)+"GeV/"+str(j)+"_projectionY_comp.png")
		
		if tag1 == '':
#			print("Generated Integral = "+str(proj_hist1.Integral()))
#			print("Interpolated Integral = "+str(proj_hist2.Integral()))
#			print("Generated/Interpolated Ratio = "+str(proj_hist1.Integral()/proj_hist2.Integral()))
			print("\n")
		
	c1.Close()

