# Uses TH3 Interpolator function
from new_interpolator_TH3 import *

if __name__ == "__main__":
    mass_generated = [15, 30, 35, 40, 45, 55, 60, 65, 70, 80, 85, 90, 95, 105, 110, 115, 120, 130, 135, 140, 145]
    mass_existing  = [10, 20, 25, 50, 75, 100, 125, 150]

    from argparse import ArgumentParser
    parser = ArgumentParser()
    parser.add_argument('-y', type=str, dest='year',
                        action='store', default='2016',
                        help='Run 2 year')
    parser.add_argument('-s', type=int, dest='mass',
                        action='store', default='15',
                        help='mass of interpolated signal')
    parser.add_argument('-a', '--all_mass', action='store_true', help='run all interpolation masses for a given year')

    args = parser.parse_args()
    if str(args.year) == "2016" or str(args.year) == "2016APV":
        ROOT.gInterpreter.Declare("Double_t widebins11[8] = {0, 200, 240, 275, 330, 700, 1000, 2000};")
    elif str(args.year) == "2017":
       	ROOT.gInterpreter.Declare("Double_t widebins11[8] = {0, 220, 260, 300, 360, 700, 1000, 2000};")
    elif str(args.year) == "2018":
       	ROOT.gInterpreter.Declare("Double_t widebins15[8] = {0, 120, 160, 200, 255, 700, 1000, 2000};")
    
    ROOT.gInterpreter.Declare("Double_t mass_bins[41] = {0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170, 175, 180, 185, 190, 195, 200};")
    #ROOT.gInterpreter.Declare("Double_t res_bins[151] = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150};")
    ROOT.gInterpreter.Declare("Double_t res_bins[5] = {0, 19, 21, 50, 51};")

    if not args.all_mass:
	print("Generating "+str(args.year)+" "+str(args.mass)+"GeV Signal")
    	i = Interpolator(args.mass, args.year, mass_existing)
    else:
        for m in mass_generated:
	    print("Generating "+str(args.year)+" "+str(m)+"GeV Signal")
            i = Interpolator(m, args.year, mass_existing)
