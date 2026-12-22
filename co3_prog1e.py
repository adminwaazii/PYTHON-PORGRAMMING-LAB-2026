import statistics as s
list1=[20,40,60,80,100]
print("Median",s.median(list1))
print("Mean",s.mean(list1))
print("Mode",s.mode(list1))
print("Harmonic Mean:",s.harmonic_mean(list1))
print("Statistic Variance:",s.variance(list1))
print()
print(s.median_low([1,3,5,7,9,11,13]))
print(s.median_low([1,3,5,7,9,11]))
print(s.median_low([-11,5.5,-3.4,7.1,-9,22]))
