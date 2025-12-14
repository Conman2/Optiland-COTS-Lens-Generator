from optiland import optic
from optiland import optimization
from optiland import analysis
from optiland.fileio import save_optiland_file

import random
import numpy

#Libary: Lens Diameter, Center Thick, Curvature Radius, Curvature Radius, Material
#Plano-Convex
PCX = [
################
# EDMUND OPTICS#
################
# [5.00, 1.87, 4.0200, numpy.inf, "N-LaSF44"],
# [5.00, 1.90, 5.8900, numpy.inf, "N-SF11"],
# [5.00, 1.64, 5.1700, numpy.inf, "N-BK7"],
# [5.00, 1.77, 6.2200, numpy.inf, "N-BK7"],
# [5.00, 1.60, 7.7500, numpy.inf, "N-BK7"],
# [5.00, 1.50, 10.340, numpy.inf, "N-BK7"],
# [5.00, 1.60, 12.920, numpy.inf, "N-BK7"],
# [5.00, 1.60, 15.500, numpy.inf, "N-BK7"],
# [6.00, 2.50, 4.7100, numpy.inf, "N-SF11"],
# [6.00, 2.50, 5.8900, numpy.inf, "N-SF11"],
# [6.00, 1.75, 6.0500, numpy.inf, "N-SF5"],
# [6.00, 1.80, 5.1700, numpy.inf, "N-BK7"],
# [6.00, 1.60, 6.2000, numpy.inf, "N-BK7"],
# [6.00, 2.00, 7.7500, numpy.inf, "N-BK7"],
# [6.00, 1.42, 9.3000, numpy.inf, "N-BK7"],
# [6.00, 1.45, 10.340, numpy.inf, "N-BK7"],
# [6.00, 1.42, 10.850, numpy.inf, "N-BK7"],
# [6.00, 1.50, 12.400, numpy.inf, "N-BK7"],
# [6.00, 1.45, 12.920, numpy.inf, "N-BK7"],
# [6.00, 1.30, 15.500, numpy.inf, "N-BK7"],
# [6.00, 1.60, 18.610, numpy.inf, "N-BK7"],
# [6.00, 1.60, 24.810, numpy.inf, "N-BK7"],
# [6.00, 1.60, 31.010, numpy.inf, "N-BK7"],
# [6.00, 1.60, 37.220, numpy.inf, "N-BK7"],
# [7.00, 2.80, 5.5000, numpy.inf, "N-SF11"],
# [7.00, 2.90, 5.1700, numpy.inf, "N-BK7"],
# [7.00, 2.60, 6.2000, numpy.inf, "N-BK7"],
# [8.00, 2.90, 6.2800, numpy.inf, "N-SF11"],
# [8.00, 3.70, 5.1700, numpy.inf, "N-BK7"],
# [8.00, 3.00, 6.2000, numpy.inf, "N-BK7"],
[9.00, 3.00, 7.0600, numpy.inf, "N-SF11"],
[9.00, 2.70, 7.8500, numpy.inf, "N-SF11"],
[9.00, 2.50, 9.4200, numpy.inf, "N-SF11"],
[9.00, 2.60, 9.0900, numpy.inf, "N-SF5"],
[9.00, 3.00, 7.7500, numpy.inf, "N-BK7"],
[9.00, 2.41, 9.3200, numpy.inf, "N-BK7"],
[9.00, 2.20, 10.340, numpy.inf, "N-BK7"],
[9.00, 1.93, 11.370, numpy.inf, "N-BK7"],
[9.00, 2.00, 12.920, numpy.inf, "N-BK7"],
[9.00, 2.50, 13.950, numpy.inf, "N-BK7"],
[9.00, 2.30, 18.610, numpy.inf, "N-BK7"],
[9.00, 1.54, 23.260, numpy.inf, "N-BK7"],
[9.00, 2.00, 27.910, numpy.inf, "N-BK7"],
[9.00, 2.00, 37.210, numpy.inf, "N-BK7"],
[9.00, 2.00, 46.510, numpy.inf, "N-BK7"],
[10.0, 3.25, 7.8500, numpy.inf, "N-SF11"],
[10.0, 2.70, 9.8100, numpy.inf, "N-SF11"],
[10.0, 3.00, 11.770, numpy.inf, "N-SF11"],
[10.0, 2.80, 9.0500, numpy.inf, "N-BK7"],
[10.0, 3.00, 10.340, numpy.inf, "N-BK7"],
[10.0, 3.00, 12.920, numpy.inf, "N-BK7"],
[10.0, 3.00, 15.500, numpy.inf, "N-BK7"],
[10.0, 3.00, 20.670, numpy.inf, "N-BK7"],
[10.0, 3.00, 25.840, numpy.inf, "N-BK7"],
[10.0, 3.00, 38.760, numpy.inf, "N-BK7"],
[10.0, 3.00, 51.680, numpy.inf, "N-BK7"],
[12.0, 4.00, 9.4200, numpy.inf, "N-SF11"],
[12.0, 4.50, 7.7500, numpy.inf, "N-BK7"],
[12.0, 3.00, 12.110, numpy.inf, "N-SF5"],
[12.0, 3.50, 10.340, numpy.inf, "N-BK7"],
[12.0, 2.80, 12.420, numpy.inf, "N-BK7"],
[12.0, 2.70, 12.920, numpy.inf, "N-BK7"],
[12.0, 3.00, 15.500, numpy.inf, "N-BK7"],
[12.0, 3.00, 18.610, numpy.inf, "N-BK7"],
[12.0, 2.70, 21.710, numpy.inf, "N-BK7"],
[12.0, 2.50, 24.820, numpy.inf, "N-BK7"],
[12.0, 1.90, 25.840, numpy.inf, "N-BK7"],
[12.0, 3.00, 27.910, numpy.inf, "N-BK7"],
[12.0, 2.50, 31.020, numpy.inf, "N-BK7"],
[12.0, 2.40, 37.210, numpy.inf, "N-BK7"],
[12.0, 2.50, 43.430, numpy.inf, "N-BK7"],
[12.0, 2.50, 51.680, numpy.inf, "N-BK7"],
[12.5, 3.75, 9.8100, numpy.inf, "N-SF11"],
[12.5, 3.10, 11.770, numpy.inf, "N-SF11"],
[12.5, 3.80, 9.0500, numpy.inf, "N-BK7"],
[12.5, 3.50, 10.340, numpy.inf, "N-BK7"],
[12.5, 3.10, 12.920, numpy.inf, "N-BK7"],
[12.5, 2.70, 15.510, numpy.inf, "N-BK7"],
[12.5, 2.40, 18.090, numpy.inf, "N-BK7"],
[12.5, 2.20, 20.670, numpy.inf, "N-BK7"],
[12.5, 2.00, 23.260, numpy.inf, "N-BK7"],
[12.5, 2.00, 25.840, numpy.inf, "N-BK7"],
[12.5, 1.70, 38.760, numpy.inf, "N-BK7"],
[12.5, 1.60, 51.680, numpy.inf, "N-BK7"],
[12.7, 4.00, 9.9700, numpy.inf, "N-SF11"],
[12.7, 5.25, 7.7500, numpy.inf, "N-BK7"],
[12.7, 4.00, 9.8700, numpy.inf, "N-BK7"],
[12.7, 3.80, 10.340, numpy.inf, "N-BK7"],
[12.7, 3.00, 13.130, numpy.inf, "N-BK7"],
[12.7, 2.70, 15.510, numpy.inf, "N-BK7"],
[12.7, 3.00, 16.430, numpy.inf, "N-BK7"],
[12.7, 3.00, 19.690, numpy.inf, "N-BK7"],
[12.7, 2.30, 20.670, numpy.inf, "N-BK7"],
[12.7, 2.75, 23.000, numpy.inf, "N-BK7"],
[12.7, 2.50, 26.250, numpy.inf, "N-BK7"],
[12.7, 1.70, 51.680, numpy.inf, "N-BK7"],
# [2.00, 0.80, 1.8400, numpy.inf, "fused_silica"],
# [2.00, 0.80, 2.7500, numpy.inf, "fused_silica"],
# [3.00, 1.45, 2.7500, numpy.inf, "fused_silica"],
# [3.00, 1.30, 4.1300, numpy.inf, "fused_silica"],
# [4.00, 1.60, 3.6700, numpy.inf, "fused_silica"],
# [4.00, 1.40, 5.5020, numpy.inf, "fused_silica"],
# [5.00, 2.00, 4.5800, numpy.inf, "fused_silica"],
# [5.00, 1.70, 6.8800, numpy.inf, "fused_silica"],
# [5.00, 1.50, 9.1700, numpy.inf, "fused_silica"],
# [5.00, 1.50, 11.460, numpy.inf, "fused_silica"],
# [6.00, 2.50, 4.1300, numpy.inf, "fused_silica"],
# [6.00, 2.00, 5.5000, numpy.inf, "fused_silica"],
# [6.00, 2.00, 6.8800, numpy.inf, "fused_silica"],
# [6.00, 2.00, 8.2500, numpy.inf, "fused_silica"],
# [6.00, 2.00, 9.6300, numpy.inf, "fused_silica"],
# [6.00, 2.00, 11.000, numpy.inf, "fused_silica"],
# [6.00, 2.00, 16.510, numpy.inf, "fused_silica"],
[9.00, 4.00, 5.5000, numpy.inf, "fused_silica"],
[9.00, 3.00, 6.1900, numpy.inf, "fused_silica"],
[9.00, 3.00, 8.2500, numpy.inf, "fused_silica"],
[9.00, 3.00, 10.090, numpy.inf, "fused_silica"],
[9.00, 2.00, 12.380, numpy.inf, "fused_silica"],
[9.00, 2.00, 16.510, numpy.inf, "fused_silica"],
[10.0, 3.00, 9.1700, numpy.inf, "fused_silica"],
[10.0, 3.00, 11.460, numpy.inf, "fused_silica"],
[12.0, 4.00, 8.2500, numpy.inf, "fused_silica"],
[12.0, 3.92, 11.460, numpy.inf, "fused_silica"],
[12.0, 3.55, 13.750, numpy.inf, "fused_silica"],
[12.0, 2.50, 16.510, numpy.inf, "fused_silica"],
[12.0, 3.13, 18.340, numpy.inf, "fused_silica"],
[12.0, 2.90, 22.920, numpy.inf, "fused_silica"],
[12.0, 2.50, 33.010, numpy.inf, "fused_silica"],
[12.0, 2.50, 38.510, numpy.inf, "fused_silica"],
[12.0, 2.44, 45.850, numpy.inf, "fused_silica"],
[15.0, 4.25, 11.460, numpy.inf, "fused_silica"],
[15.0, 3.60, 13.750, numpy.inf, "fused_silica"],
[15.0, 3.00, 20.630, numpy.inf, "fused_silica"],
[15.0, 3.00, 27.510, numpy.inf, "fused_silica"],
[15.0, 3.00, 34.390, numpy.inf, "fused_silica"],
[18.0, 5.50, 12.380, numpy.inf, "fused_silica"],
[18.0, 4.50, 16.510, numpy.inf, "fused_silica"],
[18.0, 3.50, 24.760, numpy.inf, "fused_silica"],
[20.0, 6.00, 13.750, numpy.inf, "fused_silica"],
[20.0, 5.00, 16.050, numpy.inf, "fused_silica"],
[20.0, 4.50, 18.340, numpy.inf, "fused_silica"],
[20.0, 4.00, 22.920, numpy.inf, "fused_silica"],
[20.0, 3.50, 27.510, numpy.inf, "fused_silica"],
[20.0, 3.00, 36.680, numpy.inf, "fused_silica"],
[25.0, 8.50, 16.050, numpy.inf, "fused_silica"],
[25.0, 7.25, 17.420, numpy.inf, "fused_silica"],
[25.0, 7.50, 18.340, numpy.inf, "fused_silica"],
[25.0, 5.84, 22.920, numpy.inf, "fused_silica"],
[25.0, 4.50, 27.510, numpy.inf, "fused_silica"],
[25.0, 4.43, 34.390, numpy.inf, "fused_silica"],
[25.0, 3.79, 45.850, numpy.inf, "fused_silica"],
[25.0, 3.42, 57.300, numpy.inf, "fused_silica"],
[25.0, 3.18, 68.790, numpy.inf, "fused_silica"],
[25.0, 3.01, 80.230, numpy.inf, "fused_silica"],
[25.0, 2.88, 91.690, numpy.inf, "fused_silica"],
[25.0, 2.71, 114.61, numpy.inf, "fused_silica"],
[25.0, 2.44, 183.39, numpy.inf, "fused_silica"],
[30.0, 7.00, 22.920, numpy.inf, "fused_silica"],
[30.0, 6.00, 27.510, numpy.inf, "fused_silica"],
[30.0, 5.00, 41.260, numpy.inf, "fused_silica"],
[30.0, 5.00, 55.020, numpy.inf, "fused_silica"],
[30.0, 5.00, 68.770, numpy.inf, "fused_silica"],
# [50.0, 12.5, 34.390, numpy.inf, "fused_silica"],
# [50.0, 9.00, 45.850, numpy.inf, "fused_silica"],
# [50.0, 7.00, 68.770, numpy.inf, "fused_silica"],
# [50.0, 7.00, 91.680, numpy.inf, "fused_silica"],
# [50.0, 7.00, 114.62, numpy.inf, "fused_silica"],
# [75.0, 21.0, 45.850, numpy.inf, "fused_silica"],

###########
#THOROLABS#
###########
# [2.00, 1.00, 2.1000, numpy.inf, "N-BK7"], 		 
# [2.00, 1.00, 3.1000, numpy.inf, "N-BK7"], 		 
# [3.00, 1.50, 3.1000, numpy.inf, "N-BK7"], 		 
# [3.00, 1.50, 4.7000, numpy.inf, "N-BK7"], 		 
# [6.00, 2.50, 5.2000, numpy.inf, "N-BK7"], 	 
# [6.00, 2.30, 6.2000, numpy.inf, "N-BK7"], 		 
# [6.00, 2.10, 7.7000, numpy.inf, "N-BK7"], 		 
# [6.00, 1.80, 15.500, numpy.inf, "N-BK7"], 		 
[9.00, 3.40, 6.2000, numpy.inf, "N-BK7"], 		 
[9.00, 2.50, 10.300, numpy.inf, "N-BK7"], 		 
[12.7, 5.10, 7.7000, numpy.inf, "N-BK7"], 		 
[12.7, 4.00, 10.300, numpy.inf, "N-BK7"], 		 
[12.7, 3.50, 12.900, numpy.inf, "N-BK7"], 		 
[12.7, 3.20, 15.500, numpy.inf, "N-BK7"], 		 
[12.7, 2.80, 20.600, numpy.inf, "N-BK7"], 		 
[12.7, 2.60, 25.800, numpy.inf, "N-BK7"], 		 
[12.7, 2.20, 51.500, numpy.inf, "N-BK7"], 		 
[18.0, 7.10, 10.300, numpy.inf, "N-BK7"], 		 
[18.0, 5.50, 12.900, numpy.inf, "N-BK7"], 		 
[18.0, 4.70, 15.500, numpy.inf, "N-BK7"], 		 
[18.0, 3.40, 25.800, numpy.inf, "N-BK7"], 		 
[25.0, 11.7, 13.100, numpy.inf, "N-BK7"], 		 
[25.0, 5.30, 25.800, numpy.inf, "N-BK7"], 		 
[25.0, 4.10, 38.600, numpy.inf, "N-BK7"], 		 
[25.0, 3.60, 51.500, numpy.inf, "N-BK7"], 		 
[25.0, 2.80, 103.00, numpy.inf, "N-BK7"], 		 
[25.4, 11.7, 13.100, numpy.inf, "N-BK7"], 		 
[25.4, 8.60, 15.500, numpy.inf, "N-BK7"], 		 
[25.4, 7.20, 18.000, numpy.inf, "N-BK7"], 		 
[25.4, 6.40, 20.600, numpy.inf, "N-BK7"], 		 
[25.4, 5.30, 25.800, numpy.inf, "N-BK7"], 		 
[25.4, 4.70, 30.900, numpy.inf, "N-BK7"], 		 
[25.4, 4.10, 38.600, numpy.inf, "N-BK7"], 		 
[25.4, 3.60, 51.500, numpy.inf, "N-BK7"], 		 
[25.4, 3.30, 64.400, numpy.inf, "N-BK7"], 		 
[25.4, 3.10, 77.300, numpy.inf, "N-BK7"], 		 
[25.4, 2.90, 90.100, numpy.inf, "N-BK7"], 		 
[25.4, 2.80, 103.00, numpy.inf, "N-BK7"], 		 
[25.4, 2.60, 128.80, numpy.inf, "N-BK7"], 		 
[25.4, 2.50, 154.50, numpy.inf, "N-BK7"], 		 
[25.4, 2.40, 206.00, numpy.inf, "N-BK7"], 		 
[25.4, 2.30, 257.50, numpy.inf, "N-BK7"], 		 
[25.4, 2.20, 386.30, numpy.inf, "N-BK7"], 		 
[25.4, 2.20, 515.10, numpy.inf, "N-BK7"], 		 
[25.4, 2.10, 775.20, numpy.inf, "N-BK7"], 		 
[25.4, 2.10, 1033.6, numpy.inf, "N-BK7"], 		 
[25.4, 2.10, 1292.0, numpy.inf, "N-BK7"], 		 
# [30.0, 9.00, 20.600, numpy.inf, "N-BK7"], 		 
# [30.0, 7.30, 25.800, numpy.inf, "N-BK7"], 		 
# [30.0, 5.50, 38.600, numpy.inf, "N-BK7"], 		 
# [30.0, 4.70, 51.500, numpy.inf, "N-BK7"], 		 
# [30.0, 3.10, 77.300, numpy.inf, "N-BK7"], 		 
# [30.0, 2.80, 103.00, numpy.inf, "N-BK7"], 		 
# [30.0, 2.60, 128.80, numpy.inf, "N-BK7"], 		 
# [30.0, 2.50, 154.50, numpy.inf, "N-BK7"], 		 
# [30.0, 2.30, 257.50, numpy.inf, "N-BK7"], 		 
# [38.1, 10.9, 25.800, numpy.inf, "N-BK7"], 		 
# [38.1, 7.50, 38.800, numpy.inf, "N-BK7"], 		 
# [38.1, 6.10, 51.700, numpy.inf, "N-BK7"], 		 
# [38.1, 4.90, 77.500, numpy.inf, "N-BK7"], 		 
# [38.1, 4.30, 103.40, numpy.inf, "N-BK7"], 		 
# [50.8, 16.3, 30.900, numpy.inf, "N-BK7"], 		 
# [50.8, 12.5, 38.600, numpy.inf, "N-BK7"], 		 
# [50.8, 9.70, 51.500, numpy.inf, "N-BK7"], 		 
# [50.8, 8.20, 64.400, numpy.inf, "N-BK7"], 		 
# [50.8, 7.30, 77.300, numpy.inf, "N-BK7"], 		 
# [50.8, 6.70, 90.100, numpy.inf, "N-BK7"], 		 
# [50.8, 6.20, 103.00, numpy.inf, "N-BK7"], 		 
# [50.8, 5.50, 128.80, numpy.inf, "N-BK7"], 		 
# [50.8, 5.10, 154.50, numpy.inf, "N-BK7"], 		 
# [50.8, 4.60, 206.00, numpy.inf, "N-BK7"], 		 
# [50.8, 4.30, 257.50, numpy.inf, "N-BK7"], 		 
# [50.8, 3.80, 386.30, numpy.inf, "N-BK7"], 		 
# [50.8, 3.60, 515.10, numpy.inf, "N-BK7"], 		 
# [75.0, 24.2, 43.800, numpy.inf, "N-BK7"], 		 
# [75.0, 19.2, 51.500, numpy.inf, "N-BK7"], 		 
# [75.0, 12.7, 77.300, numpy.inf, "N-BK7"], 		 
# [75.0, 10.1, 103.00, numpy.inf, "N-BK7"],

# [2.00, 1.00, 1.800, numpy.inf, "fused_silica"],  
# [2.00, 1.00, 2.800, numpy.inf, "fused_silica"],  
# [3.00, 1.50, 2.800, numpy.inf, "fused_silica"],  
# [3.00, 1.50, 4.100, numpy.inf, "fused_silica"],  
# [5.00, 2.20, 4.600, numpy.inf, "fused_silica"],  
# [6.00, 2.60, 4.600, numpy.inf, "fused_silica"],  
# [6.00, 2.20, 6.900, numpy.inf, "fused_silica"],  
# [6.00, 2.00, 9.200, numpy.inf, "fused_silica"],  
# [6.00, 1.80, 13.80, numpy.inf, "fused_silica"],  
[12.7, 4.30, 9.200, numpy.inf, "fused_silica"],  
[12.7, 3.40, 13.80, numpy.inf, "fused_silica"],  
[12.7, 2.90, 18.40, numpy.inf, "fused_silica"],  
[12.7, 2.70, 23.00, numpy.inf, "fused_silica"],  
[12.7, 2.40, 34.50, numpy.inf, "fused_silica"],  
[12.7, 2.20, 46.00, numpy.inf, "fused_silica"],  
[25.4, 8.20, 16.10, numpy.inf, "fused_silica"],  
[25.4, 7.10, 18.40, numpy.inf, "fused_silica"],  
[25.4, 5.80, 23.00, numpy.inf, "fused_silica"],  
[25.4, 4.40, 34.50, numpy.inf, "fused_silica"],  
[25.4, 3.80, 46.00, numpy.inf, "fused_silica"],  
[25.4, 3.40, 57.50, numpy.inf, "fused_silica"],  	
[25.4, 3.20, 69.00, numpy.inf, "fused_silica"],  	
[25.4, 3.00, 80.50, numpy.inf, "fused_silica"],  	
[25.4, 2.90, 92.00, numpy.inf, "fused_silica"],  	
[25.4, 2.70, 115.0, numpy.inf, "fused_silica"],  	
[25.4, 2.60, 138.0, numpy.inf, "fused_silica"],  	
[25.4, 2.40, 230.0, numpy.inf, "fused_silica"],  	
[25.4, 2.20, 345.1, numpy.inf, "fused_silica"],  	
[25.4, 2.20, 460.1, numpy.inf, "fused_silica"],  
# [50.8, 19.8, 27.60, numpy.inf, "fused_silica"],  
# [50.8, 14.2, 34.50, numpy.inf, "fused_silica"],  
# [50.8, 10.7, 46.00, numpy.inf, "fused_silica"],  
# [50.8, 7.80, 69.00, numpy.inf, "fused_silica"], 	
# [50.8, 6.60, 92.00, numpy.inf, "fused_silica"], 	
# [50.8, 5.80, 115.0, numpy.inf, "fused_silica"], 	
# [50.8, 5.40, 138.0, numpy.inf, "fused_silica"], 	
# [50.8, 4.40, 230.0, numpy.inf, "fused_silica"], 	
# [50.8, 3.90, 345.1, numpy.inf, "fused_silica"], 	
# [50.8, 3.70, 460.1, numpy.inf, "fused_silica"], 
# [75.0, 26.9, 41.40, numpy.inf, "fused_silica"],  
# [75.0, 14.1, 69.00, numpy.inf, "fused_silica"],  
# [75.0, 11.0, 92.00, numpy.inf, "fused_silica"],  
# [75.0, 6.10, 230.0, numpy.inf, "fused_silica"],  	
]

#Double-Concave
DCV = [
################
# EDMUND OPTICS#
################
[12.0, 2.00, -18.64, 18.64, "fused_silica"],
[12.0, 2.00, -27.81, 27.81, "fused_silica"],
[12.0, 2.00, -32.40, 32.40, "fused_silica"],
[12.0, 2.00, -41.57, 41.57, "fused_silica"],
[25.0, 2.50, -46.23, 46.23, "fused_silica"],
[25.0, 2.50, -92.08, 92.08, "fused_silica"],
[25.0, 2.50, -115.0, 115.0, "fused_silica"],
# [6.00, 1.50, -9.740, 9.740, "N-SF11"],
# [6.00, 1.00, -9.470, 9.470, "N-BK7"],
# [6.00, 1.00, -12.57, 12.57, "N-BK7"],
[9.00, 2.25, -14.60, 14.60, "N-SF11"],
[9.00, 1.50, -19.16, 19.16, "N-SF11"],
[9.00, 1.50, -18.86, 18.86, "N-BK7"],
[12.0, 3.00, -19.47, 19.47, "N-SF11"],
[12.0, 2.00, -18.94, 18.94, "N-BK7"],
[12.0, 2.00, -25.14, 25.14, "N-BK7"],
[20.0, 2.00, -31.82, 31.82, "N-SF11"],
[25.0, 2.50, -39.78, 39.78, "N-SF11"],
[25.0, 2.50, -52.10, 52.10, "N-BK7"],
[25.0, 5.00, -104.2, 104.2, "N-BK7"],

###########
#THOROLABS#
###########
# [6.00, 1.5, -9.700, 9.700, "N-SF11"],
[9.00, 2.0, -14.40, 14.40, "N-SF11"],
[12.7, 3.0, -24.00, 24.00, "N-SF11"],
[12.7, 3.5, -52.10, 52.10, "N-BK7"],
[25.4, 3.0, -39.60, 39.60, "N-SF11"],
[25.4, 3.0, -52.00, 52.00, "N-BK7"],
[25.4, 3.5, -77.90, 77.90, "N-BK7"],
[25.4, 4.0, -103.7, 103.7, "N-BK7"],
]

#Plano-Concave
PCV = [
# [6.00, 2.00, -4.1300, numpy.inf, "fused_silica"],
# [6.00, 2.00, -5.5000, numpy.inf, "fused_silica"],
# [6.00, 2.00, -8.2500, numpy.inf, "fused_silica"],
[9.00, 2.00, -6.2000, numpy.inf, "fused_silica"],
[9.00, 2.00, -8.2500, numpy.inf, "fused_silica"],
[9.00, 2.00, -12.400, numpy.inf, "fused_silica"],
[12.0, 2.00, -11.460, numpy.inf, "fused_silica"],
[12.0, 2.00, -13.750, numpy.inf, "fused_silica"],
[12.0, 2.00, -18.330, numpy.inf, "fused_silica"],
[12.0, 2.00, -22.920, numpy.inf, "fused_silica"],
[12.0, 2.00, -45.850, numpy.inf, "fused_silica"],
[25.0, 2.00, -22.920, numpy.inf, "fused_silica"],
[25.0, 2.50, -34.380, numpy.inf, "fused_silica"],
[25.0, 2.50, -45.840, numpy.inf, "fused_silica"],
[25.0, 2.50, -68.760, numpy.inf, "fused_silica"],
[25.0, 2.50, -91.690, numpy.inf, "fused_silica"],
[25.0, 2.50, -114.61, numpy.inf, "fused_silica"],
# [3.00, 1.00, -4.7100, numpy.inf, "N-SF11"],
# [3.00, 1.00, -7.0600, numpy.inf, "N-SF11"],
# [6.00, 1.50, -4.7100, numpy.inf, "N-SF11"],
# [6.00, 1.50, -7.0600, numpy.inf, "N-SF11"],
# [6.00, 1.50, -6.2000, numpy.inf, "N-BK7"],
# [6.00, 2.00, -7.7500, numpy.inf, "N-BK7"],
# [6.00, 2.00, -9.3000, numpy.inf, "N-BK7"],
[9.00, 2.25, -7.0700, numpy.inf, "N-SF11"],
[9.00, 2.25, -9.4200, numpy.inf, "N-SF11"],
[9.00, 2.25, -14.120, numpy.inf, "N-SF11"],
[9.00, 3.00, -21.190, numpy.inf, "N-SF11"],
[12.0, 2.20, -9.4200, numpy.inf, "N-SF11"],
[12.0, 3.00, -11.770, numpy.inf, "N-SF11"],
[12.0, 3.50, -14.120, numpy.inf, "N-SF11"],
[12.0, 3.50, -12.400, numpy.inf, "N-BK7"],
[12.0, 3.50, -24.810, numpy.inf, "N-BK7"],
[20.0, 3.50, -23.540, numpy.inf, "N-SF11"],
[20.0, 3.50, -20.670, numpy.inf, "N-BK7"],
[20.0, 3.50, -25.840, numpy.inf, "N-BK7"],
[20.0, 3.50, -51.680, numpy.inf, "N-BK7"],
[25.0, 3.50, -19.620, numpy.inf, "N-SF11"],
[25.0, 3.50, -27.470, numpy.inf, "N-SF11"],
[25.0, 3.50, -25.840, numpy.inf, "N-BK7"],
[25.0, 3.50, -51.680, numpy.inf, "N-BK7"],
[50.0, 5.00, -51.680, numpy.inf, "N-BK7"],
[50.0, 5.00, -64.600, numpy.inf, "N-BK7"],
]

#Double-Convex
DCX = [
# [6.00, 4.100, 4.7600, -4.7600, "fused_silica"],
# [6.00, 2.700, 7.8000, -7.8000, "fused_silica"],
# [6.00, 2.200, 10.650, -10.650, "fused_silica"],
# [6.00, 2.000, 16.180, -16.180, "fused_silica"],
# [6.00, 2.000, 21.690, -21.690, "fused_silica"],
[9.00, 4.900, 7.3900, -7.3900, "fused_silica"],
[9.00, 3.300, 11.840, -11.840, "fused_silica"],
[9.00, 2.600, 16.090, -16.090, "fused_silica"],
[9.00, 2.500, 24.360, -24.360, "fused_silica"],
[9.00, 2.000, 32.690, -32.690, "fused_silica"],
[12.0, 7.090, 9.7400, -9.7400, "fused_silica"],
[12.0, 4.500, 13.010, -13.010, "fused_silica"],
[12.0, 4.370, 17.630, -17.630, "fused_silica"],
[12.0, 3.100, 21.510, -21.510, "fused_silica"],
[12.0, 3.520, 26.940, -26.940, "fused_silica"],
[12.0, 3.290, 31.570, -31.570, "fused_silica"],
[12.0, 2.990, 40.790, -40.790, "fused_silica"],
[12.0, 2.590, 68.360, -68.360, "fused_silica"],
[18.0, 7.640, 17.050, -17.050, "fused_silica"],
[18.0, 4.290, 35.990, -35.990, "fused_silica"],
[25.0, 10.90, 21.060, -21.060, "fused_silica"],
[25.0, 5.660, 44.940, -44.940, "fused_silica"],
[25.0, 5.520, 54.140, -54.140, "fused_silica"],
[25.0, 4.870, 68.550, -68.550, "fused_silica"],
[25.0, 3.780, 91.090, -91.090, "fused_silica"],
[25.0, 3.420, 114.08, -114.08, "fused_silica"],
[25.0, 3.680, 136.96, -136.96, "fused_silica"],
[25.0, 3.380, 182.85, -182.85, "fused_silica"],
[25.0, 3.210, 228.73, -228.73, "fused_silica"],
[25.0, 3.090, 274.60, -274.60, "fused_silica"],
[25.0, 3.350, 457.93, -457.93, "fused_silica"],
[30.0, 13.08, 25.272, -25.272, "fused_silica"],
# [40.0, 17.44, 33.690, -33.690, "fused_silica"],
# [50.0, 21.80, 42.120, -42.120, "fused_silica"],
# [50.0, 8.250, 90.380, -90.380, "fused_silica"],
# [50.0, 5.810, 136.62, -136.62, "fused_silica"],
# [50.0, 4.670, 182.65, -182.65, "fused_silica"],
# [3.00, 2.300, 3.5000, -3.5000, "N-SF5"],
# [3.00, 2.000, 4.2900, -4.2900, "N-BK7"],
# [3.00, 1.800, 5.8800, -5.8800, "N-BK7"],
# [3.00, 1.600, 9.0200, -9.0200, "N-BK7"],
# [4.50, 2.600, 6.5800, -6.5800, "N-LaSF44"],
# [4.50, 2.380, 8.8800, -8.8800, "N-BK7"],
# [5.00, 2.500, 6.1800, -6.1800, "N-SF5"],
# [5.00, 2.000, 9.9800, -9.9800, "N-BK7"],
# [5.00, 2.000, 15.160, -15.160, "N-BK7"],
# [5.00, 1.500, 20.410, -20.410, "N-BK7"],
# [5.00, 1.500, 25.580, -25.580, "N-BK7"],
# [6.00, 2.540, 7.5900, -7.5900, "N-SF5"],
# [6.00, 2.250, 8.9100, -8.9100, "N-BK7"],
# [6.00, 2.400, 11.980, -11.980, "N-BK7"],
# [6.00, 2.200, 18.220, -18.220, "N-BK7"],
# [6.00, 2.600, 24.360, -24.360, "N-BK7"],
# [6.00, 2.300, 30.610, -30.610, "N-BK7"],
# [6.00, 2.000, 36.870, -36.870, "N-BK7"],
[9.00, 3.450, 11.380, -11.380, "N-SF5"],
[9.00, 2.750, 13.460, -13.460, "N-BK7"],
[9.00, 2.600, 18.150, -18.150, "N-BK7"],
[9.00, 2.740, 27.430, -27.430, "N-BK7"],
[9.00, 2.550, 36.770, -36.770, "N-BK7"],
[9.00, 2.500, 46.080, -46.080, "N-BK7"],
[10.0, 3.500, 12.710, -12.710, "N-SF5"],
[10.0, 3.500, 14.880, -14.880, "N-BK7"],
[10.0, 2.500, 20.240, -20.240, "N-BK7"],
[10.0, 2.500, 25.410, -25.410, "N-BK7"],
[10.0, 2.500, 30.580, -30.580, "N-BK7"],
[10.0, 2.500, 40.910, -40.910, "N-BK7"],
[10.0, 2.500, 51.250, -51.250, "N-BK7"],
[10.0, 2.500, 102.93, -102.93, "N-BK7"],
[12.0, 3.850, 15.340, -15.340, "N-SF5"],
[12.0, 3.480, 18.010, -18.010, "N-BK7"],
[12.0, 4.000, 24.110, -24.110, "N-BK7"],
[12.0, 3.700, 30.360, -30.360, "N-BK7"],
[12.0, 3.300, 36.650, -36.650, "N-BK7"],
[12.0, 2.740, 49.140, -49.140, "N-BK7"],
[12.0, 2.800, 73.970, -73.970, "N-BK7"],
]

#Positive-Meniscus 
PMC = [
[25.4, 3.6, 32.10, 82.200, "N-BK7"],
[25.4, 3.3, 40.60, 106.90, "N-BK7"],
[25.4, 3.1, 49.10, 131.60, "N-BK7"],
[25.4, 2.8, 66.20, 182.20, "N-BK7"],
[25.4, 2.5, 100.9, 288.20, "N-BK7"],
# [50.8, 9.7, 30.30, 65.800, "N-BK7"],
# [50.8, 7.3, 47.90, 119.30, "N-BK7"],
# [50.8, 6.2, 65.20, 171.60, "N-BK7"],
# [50.8, 5.5, 82.50, 224.70, "N-BK7"],
# [50.8, 5.1, 100.1, 279.10, "N-BK7"],
[25.4, 4.0, 31.00, 91.200, "fused_silica"],
[25.4, 3.2, 47.60, 149.80, "fused_silica"],
[25.4, 2.9, 64.20, 209.80, "fused_silica"],
[25.4, 2.6, 97.60, 330.60, "fused_silica"],
[25.4, 2.4, 166.8, 603.40, "fused_silica"],
[25.4, 2.2, 348.0, 1425.7, "fused_silica"],
]

#Negative-Meniscus 
NMC = [
[25.4, 3.0, 100.0, 33.70, "N-BK7"],
[25.4, 3.0, 100.0, 43.10, "N-BK7"],
[25.4, 3.0, 100.0, 50.20, "N-BK7"],
[25.4, 3.0, 250.0, 95.10, "N-BK7"],
[25.4, 3.0, 250.0, 112.5, "N-BK7"],
[25.4, 3.0, 250.0, 126.3, "N-BK7"],
[25.4, 3.0, 500.0, 253.2, "N-BK7"],
[25.4, 3.0, 100.0, 33.70, "N-BK7"],
[25.4, 3.0, 100.0, 43.10, "N-BK7"],
[25.4, 3.0, 100.0, 50.20, "N-BK7"],
[25.4, 3.0, 250.0, 95.10, "N-BK7"],
[25.4, 3.0, 250.0, 112.5, "N-BK7"],
[25.4, 3.0, 250.0, 126.3, "N-BK7"],
[25.4, 3.0, 500.0, 253.2, "N-BK7"],
[25.4, 3.0, 100.0, 33.70, "N-BK7"],
[25.4, 3.0, 100.0, 43.10, "N-BK7"],
[25.4, 3.0, 100.0, 50.20, "N-BK7"],
[25.4, 3.0, 250.0, 95.10, "N-BK7"],
[25.4, 3.0, 250.0, 112.5, "N-BK7"],
[25.4, 3.0, 250.0, 126.3, "N-BK7"],
[25.4, 3.0, 500.0, 253.2, "N-BK7"],
[25.4, 3.0, 100.0, 33.70, "N-BK7"],
[25.4, 3.0, 100.0, 43.10, "N-BK7"],
[25.4, 3.0, 100.0, 50.20, "N-BK7"],
[25.4, 3.0, 250.0, 95.10, "N-BK7"],
[25.4, 3.0, 250.0, 112.5, "N-BK7"],
[25.4, 3.0, 250.0, 126.3, "N-BK7"],
[25.4, 3.0, 500.0, 253.2, "N-BK7"],
[25.4, 3.0, 150.0, 35.00, "fused_silica"], 
[25.4, 3.0, 150.0, 47.00, "fused_silica"],
[25.4, 3.5, 150.0, 56.60, "fused_silica"],
[25.4, 3.5, 150.0, 71.40, "fused_silica"],
[25.4, 3.5, 200.0, 106.4, "fused_silica"],
[25.4, 4.0, 300.0, 180.8, "fused_silica"],
]

#Combine Optical Elemenets
all_elm = PCX + DCV + PCV + DCX + PMC + NMC

#Objective Object, Element Index, Element Library, Element Spacing, Stop Position, Element Orientation
def random_element(objective, ind, lib, spac, stop, orn):
    #Random Element
    rand=random.randrange(0, len(lib))
    
    #Randomise Orientation
    if orn == 0: 
        objective.add_surface(index=ind,   thickness=lib[rand][1], radius=lib[rand][2], material=lib[rand][4])
        objective.add_surface(index=ind+1, thickness=spac,         radius=lib[rand][3], is_stop=stop)  
    else:
        objective.add_surface(index=ind,   thickness=lib[rand][1], radius=-lib[rand][3], material=lib[rand][4])
        objective.add_surface(index=ind+1, thickness=spac,         radius=-lib[rand][2], is_stop=stop)

    return ind+2

#Makes a random objective
def random_triplet(objective):
    #Object Plane
    objective.add_surface(index=0, radius=numpy.inf, thickness=numpy.inf)

    #Add a random Plano-Convex
    index = 1
    #index = random_element(objective, index, PMC, 2.5,  False, 0) #Random Positive-Meniscus'
    PCX_PMC_NMC = PCX + PMC + NMC
    index = random_element(objective, index, PCX_PMC_NMC, 7.5,  False, 0) #Random Plano-Convex
    index = random_element(objective, index, DCV, 1,  False , 0) #Random Double-Concave
    
    objective.add_surface(index=index, thickness=6.5, is_stop=True) #Add stop
    
    index = random_element(objective, index+1, PCX_PMC_NMC, 40, False, 1) #Random Plano-Convex

    #Add sensor filter
    #objective.add_surface(index=index,   thickness=1.5, material="H-K9L")

    #Add Image Plane
    #objective.add_surface(index=index+1, thickness=1.0)
    objective.add_surface(index=index)

    #Setup Apeture
    objective.set_aperture(aperture_type="imageFNO", value=8)

    #Setup Feild
    objective.set_field_type(field_type="paraxial_image_height")
    objective.add_field(y=0)
    objective.add_field(y=11)
    objective.add_field(y=22)

    #Setup Wavelength
    objective.add_wavelength(value=0.48)
    objective.add_wavelength(value=0.55, is_primary=True)
    objective.add_wavelength(value=0.65)

    #IDK what this does lol
    objective.update_paraxial()

    #Image random triplet
    #objective.draw()

#Makes a random objective
def random_objective(objective, no_elm, stp_ind):
    #Object Plane
    objective.add_surface(index=0, radius=numpy.inf, thickness=numpy.inf)

    #Add a random Plano-Convex
    index = 1

    for i in range(no_elm):
        #Pick a random element
        if i == no_elm-1:
            index = random_element(objective, index, all_elm, 40,  False, 0) #Random Plano-Convex
        else:
            index = random_element(objective, index, all_elm, 5,  False, 0) #Random Plano-Convex
        
        #Place Stop
        if i == stp_ind:
            objective.add_surface(index=index, thickness=1, is_stop=True) #Add stop
            index += 1

    #Add Image Plane
    objective.add_surface(index=index)

    #Setup Apeture
    objective.set_aperture(aperture_type="imageFNO", value=8)

    #Setup Feild
    objective.set_field_type(field_type="paraxial_image_height")
    objective.add_field(y=0)
    objective.add_field(y=11)
    objective.add_field(y=22)

    #Setup Wavelength
    objective.add_wavelength(value=0.48)
    objective.add_wavelength(value=0.55, is_primary=True)
    objective.add_wavelength(value=0.65)

    #IDK what this does lol
    objective.update_paraxial()

#Setup Optimization Function   
def obj_optimization(objective):
    #RMS Optimization for each field
    for field in objective.fields.get_field_coords():
        input_data = {
            "optic": objective,
            "surface_number": -1,
            "Hx": field[0],
            "Hy": field[1],
            "wavelength": "all",
            "num_rays": 5,
        }
        problem.add_operand(
            operand_type="rms_spot_size",
            target=0,
            weight=10,
            input_data=input_data,
        )

    #Focal Length Range
    problem.add_operand(
        operand_type="f2",
        #min_val=40,
        #max_val=50,
        weight=1,
        input_data={"optic": objective},
    )   

#Main
loop = 1
while loop ==1:
    #Make objective object
    objective = optic.Optic()

    #Generate Objective
    try:
        lens_amnt = 3 #random.randrange(3,6) #3
        stop_spot = 2#random.randrange(1,lens_amnt-1) #2
        #random_objective(objective, lens_amnt, stop_spot)
        random_triplet(objective)

    except ValueError:
        continue

    #Lens Specs
    objective.info()

    #Optimization 
    problem = optimization.OptimizationProblem()

    #Setup Merit Function
    obj_optimization(objective)

    #Set optimization variables (Spacing Only)
    low_spacing = 1 
    high_spacing = 20 
    for i in range(1, lens_amnt):
        if i-1 <= stop_spot:
            problem.add_variable(objective, "thickness", surface_number=i*2, min_val=low_spacing, max_val=high_spacing)
            if i-1 == stop_spot:
                problem.add_variable(objective, "thickness", surface_number=i*2+1, min_val=low_spacing, max_val=high_spacing)
        else:
            problem.add_variable(objective, "thickness", surface_number=i*2+1, min_val=low_spacing, max_val=high_spacing)
    
    problem.add_variable(objective, "thickness", surface_number=i*2+3, min_val=25, max_val=75)

    #Set acceptable feild curvature
    #problem.add_variable(objective, "radius",    surface_number=i*2+4, min_val=-250, max_val=250)

    #This is an Error Point for shit lenses
    try:
        problem.info()
    except ValueError:
        continue 
    
    #Run Optimizer
    optimizer = optimization.OptimizerGeneric(problem)
    optimizer.optimize()

    #problem.info()

    #Unsure if this is needed or not
    objective.image_solve()

    #Measure performance 
    spot = analysis.SpotDiagram(objective)
    rms = spot.rms_spot_radius()

    #If it is any good, let me know
    if rms[0][1] < 0.02 and rms[1][1] < 0.02 and rms[2][1] < 0.4 and objective.surface_group.get_thickness(7) < 75:
        #Print Info
        objective.info()   
       
        #Draw Objective
        objective.draw()  

        problem.info()
