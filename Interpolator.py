'''
Class to handle interpolation between two existing signal mass points.
'''
import ROOT

pT = {}
pT[2016] = [200, 240, 275, 330, 700]
pT[2017] = [220, 260, 300, 360, 700]
pT[2017] = [120, 160, 200, 255, 700]
mass_existing  = [10, 20, 25, 50, 75, 100, 125, 150]
mass_generated = [15, 30, 35, 40, 45, 55, 60, 65, 70, 80, 85, 90, 95, 105, 110, 115, 120, 130, 135, 140, 145]

# X = mass
xMin = 10
xMax = 150
nX   = 28

# Y = pT
yMin = 120
yMax = 700
nY   = 15

class Interpolator:
    def __init__(self, pT, mass, year):
        self.m1, self.m2 = self._get_interp_pairs(mass)
        self.pT = pT
        self.mass = mass
        self.signal = f'{pT}-{mass}'
        # RooRealVars
        self.x = ROOT.RooRealVar('mass','mass',xMin,xMax)
        self.y = ROOT.RooRealVar('pT','pT',yMin,yMax)
        self.year = year
        self.histos = self._get_histos()
        self.f1, self.f2 = self._get_file_pairs()
        # memory management
        self.allVars = []

    def _get_interp_pairs(self, mass):
        '''Determines the two existing signals between which to interpolate'''
        m1 = None
        m2 = None
        for mp in mass_existing:
            if mp <= mass:
                m1 = mp
            else:
                m2 = mp
                break
        return m1, m2
    
    def _get_yield_pairs(self, hist):
        '''Gets the yields for the m1 and m2, given a run2 year and histogram'''
        yields = []
        for f in [self.f1, self.f2]:
            h = f.Get(hist)
            y = h.Integral()
            yields.append(y)
        return yields
    
    def _get_file_pairs(self):
        files = []
        for m in [self.m1, self.m2]:
            sig = f'{self.pT}-{m}'
            eosFile = f'/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Input/SigFile_{self.year}.root'
            try:
                f = ROOT.TFile.Open(eosFile)
            except:
                raise FileNotFoundError(f'ERROR: file {eosFile} not found...')
            files.append(f)
        return files          

    def _get_histos(self):
        '''Gets all histograms for a given year'''
        sig = f'{self.pT}-{self.m1}'
        eosFile = f'/users/h2/akobert/CMSSW_11_3_4/src/Interpolation/Input/SigFile_{self.year}.root'
        try:
            f = ROOT.TFile.Open(eosFile)
        except:
            raise FileNotFoundError(f'ERROR: file {eosFile} not found...')
        allHists = [i.GetName() for i in f.GetListOfKeys() if ('Sig' in i.GetName())]
        return allHists
    
    def _create_RDH_PDF(self, h):
        '''Create a RooDataHist and RooHistPdf from a TH2'''
        xvar = ROOT.RooRealVar('mass','mass',xMin,xMax)
        yvar = ROOT.RooRealVar('pT','pT',yMin,yMax)
        RAL_myvars = ROOT.RooArgList(xvar,yvar)
        RAS_myvars = ROOT.RooArgSet(RAL_myvars)
        RDH = ROOT.RooDataHist('RDH','RDH',RAL_myvars,h)
        RHP = ROOT.RooHistPdf('RHP','RHP',RAS_myvars,RDH)
        return RDH, RHP

    def _getBin(self, binning, val):
        '''Get the bin number corresponding to a given value in a RooBinning object'''
        if (val > binning.highBound()):
            return binning.numBins()
        else:
            return binning.binNumber(val)
        
    def _linearInterpolate(self, x, x1, y1, x2, y2):
        return y1 + ( (x - x1) * (y2 - y1) ) / (x2 - x1)

    def FitShape(self, f, histName):
        '''Fit a given histogram with a 2D DSCB function. Return the PDFs along x and y'''
        h = f.Get(histName)
        RDH, RHP = self._create_RDH_PDF(h)
        print('fitting shape...')
        # Set up the DSCB objects in X and Y. Unfortunately, these parameters are mostly not known a-priori and hard to estimate initial values for.
        muX = ROOT.RooRealVar(f"muX-{self.pT}-{self.mass}","muX",float(self.mass), 10. ,150.)
        wdX = ROOT.RooRealVar(f"wdX-{self.pT}-{self.mass}","wdX",20., 0.001 ,100.)
        a1X = ROOT.RooRealVar(f"a1X-{self.pT}-{self.mass}","a1X",5., 0.001, 100.)
        p1X = ROOT.RooRealVar(f"p1X-{self.pT}-{self.mass}","p1X",15., 2., 100.)
        a2X = ROOT.RooRealVar(f"a2X-{self.pT}-{self.mass}","a2X",5., 0.001, 100.)
        p2X = ROOT.RooRealVar(f"p2X-{self.pT}-{self.mass}","p2X",5., 0.001, 100.)
        muY = ROOT.RooRealVar(f"muY-{self.pT}-{self.mass}","muY",float(self.pT), 120 ,700.)
        wdY = ROOT.RooRealVar(f"wdY-{self.pT}-{self.mass}","wdY",140., 0.001, 500.)
        a1Y = ROOT.RooRealVar(f"a1Y-{self.pT}-{self.mass}","a1Y",10., 0.001 ,100.)
        p1Y = ROOT.RooRealVar(f"p1Y-{self.pT}-{self.mass}","p1Y",10., 0.001 ,100.)
        a2Y = ROOT.RooRealVar(f"a2Y-{self.pT}-{self.mass}","a2Y",10., 0.001 ,100.)
        p2Y = ROOT.RooRealVar(f"p2Y-{self.pT}-{self.mass}","p2Y",10., 0.001 ,100.)
        cbX = ROOT.RooCrystalBall(f"DSCBX-{self.pT}-{self.mass}","DSCBX",self.x,muX,wdX,a1X,p1X,a2X,p2X)
        cbY = ROOT.RooCrystalBall(f"DSCBY-{self.pT}-{self.mass}","DSCBY",self.y,muY,wdY,a1Y,p1Y,a2Y,p2Y)
        # Create the model as a product of the two DSCBs
        model = ROOT.RooProdPdf(f"model","model", ROOT.RooArgList(cbX, cbY))
        # Fit the model to the RooDataHist for the given signal
        fitResult = model.fitTo(RDH,ROOT.RooFit.Save())
        for v in [muX, wdX, a1X, p1X, a2X, p2X, muY, wdY, a1Y, p1Y, a2Y, p2Y, cbX, cbY, model, fitResult]:
            self.allVars.append(v)
        return cbX, cbY
    
    def Interpolate(self, histName):
        '''Interpolate between the two signal shapes for a given histo'''
        print('interpolating')
        # Get the PDFs for the existing signals
        pdf1x, pdf1y = self.FitShape(self.f1, histName)
        pdf2x, pdf2y = self.FitShape(self.f2, histName)
        print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        # Get the alpha parameter to morph the pdf
        alpha = 1.-(float(self.mass) - float(self.m1)/float(self.m2) - float(self.m1))
        rmass = ROOT.RooRealVar(f'rmass-{self.pT}-{self.mass}', "rmass", alpha, 0., 1.)
        # Perform the morph
        print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        pdf_mx = ROOT.RooIntegralMorph(f'morph_{self.pT}-{self.mass}-{histName}_X', f'morph_{self.pT}-{self.mass}-{histName}_X', pdf1x, pdf2x, self.x, rmass)
        print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        pdf_my = ROOT.RooIntegralMorph(f'morph_{self.pT}-{self.mass}-{histName}_Y', f'morph_{self.pT}-{self.mass}-{histName}_Y', pdf1y, pdf2y, self.y, rmass)
        print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        # Create the product of the two PDFs to get the 2D shape 
        pdf_out = ROOT.RooProdPdf(f"{self.pT}-{self.mass}-{histName}",f"{self.pT}-{self.mass}-{histName} INTERPOLATED", ROOT.RooArgList(pdf_mx, pdf_my))

        hist = pdf_out.createHistogram(histName, self.x, ROOT.RooFit.Binning(50,60.,560.), ROOT.RooFit.YVar(self.y,ROOT.RooFit.Binning(27,800.,3500.)))
        # Now get the yields for m1 and m2 for this region so we can interpolate between
        n1, n2 = self._get_yield_pairs(histName)
        m_n = self._linearInterpolate(float(self.mass), float(self.m1), n1, float(self.m2), n2)
        hist.Scale(m_n)
        return hist

    def InterpolateAllHists(self):
        fOut = ROOT.TFile.Open(f'rootfiles/THselection_TprimeB-{self.pT}-{self.mass}_{self.year}.root', 'RECREATE')
        fOut.cd()
        with ROOT.TDirectory.TContext(fOut):
            for histName in self._get_histos():
                hOut = self.Interpolate(histName)
                hOut.SetDirectory(fOut)
                fOut.cd()
                hOut.SetName(hOut.GetName().replace('__mass_pT',''))
                hOut.Write()
        fOut.Close()
