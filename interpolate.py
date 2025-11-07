from new_interpolator import *
import sys

if __name__ == "__main__":
    mass_generated = [15, 30, 35, 40, 45, 55, 60, 65, 70, 80, 85, 90, 95, 105, 110, 115, 120, 130, 135, 140, 145]
    mass_existing  = [10, 20, 25, 50, 75, 100, 125, 150]

    # Trying to recreate some sigs as a cross-check
    #mass_generated = [15, 30, 35, 40, 45, 55, 60, 65, 70, 80, 85, 90, 95, 105, 110, 115, 120, 125, 130, 135, 140, 145]
    #mass_existing  = [10, 20, 25, 50, 75, 100, 150]

    from argparse import ArgumentParser
    parser = ArgumentParser()
    parser.add_argument('-y', type=str, dest='year',
                        action='store', default='2016',
                        help='Run 2 year')
    parser.add_argument('-s', type=int, dest='mass',
                        action='store', default='15',
                        help='mass of interpolated signal')
    parser.add_argument('-a', '--all_mass', action='store_true', help='run all interpolation masses for a given year')
    parser.add_argument('-r', '--regenerate', action='store_true', default=False, help='regenerate existing masses instead of interpolate new ones')

    args = parser.parse_args()
    if str(args.year) == "2016" or str(args.year) == "2016APV":
        ROOT.gInterpreter.Declare("Double_t widebins11[8] = {0, 200, 240, 275, 330, 700, 1000, 2000};")
    elif str(args.year) == "2017":
       	ROOT.gInterpreter.Declare("Double_t widebins11[8] = {0, 220, 260, 300, 360, 700, 1000, 2000};")
    elif str(args.year) == "2018":
       	ROOT.gInterpreter.Declare("Double_t widebins15[8] = {0, 120, 160, 200, 255, 700, 1000, 2000};")

    if args.regenerate:
	print("Regenerating "+str(args.year)+" Signals")
	for m in mass_existing[1:-1]:
	    print("Regenerating "+str(m)+"GeV Signal")
	    mass_copy = mass_existing[:]
	    mass_copy.remove(m)
	    i = Interpolator(m, args.year, mass_copy, args.regenerate)
	if not args.all_mass: sys.exit(0)

    if not args.all_mass:
	print("Generating "+str(args.year)+" "+str(args.mass)+"GeV Signal")
    	i = Interpolator(args.mass, args.year, mass_existing, args.regenerate)
    else:
        for m in mass_generated:
	    print("Generating "+str(args.year)+" "+str(m)+"GeV Signal")
            i = Interpolator(m, args.year, mass_existing, args.regenerate)
