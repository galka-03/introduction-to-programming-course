# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.
import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=(2, 8, 10))
print(data.shape)
print(data[:3])
# print(data[:,1])

# Step 2. Make year, east_mm and north_mm from the three columns.
year = data[:,0]
east_mm = data[:,1]*1000
north_mm = data[:,2]*1000

table = np.array([year,east_mm,north_mm]).T
print(table)
# Step 3. Keep the days before the earthquake (year < 2004.742).
#         Make t and east. Print how many days, and the first and last year.
before = year<2004.742
print(before.sum())

t = year[before]
east = east_mm[before]
print(t[0])
print(t[-1])

# Step 4. Plot east against t. Save results/east_raw.png.

plt.plot(t, east, ".", markersize=2)
plt.xlabel("years before earthquake")
plt.ylabel("East position [mm]")
plt.savefig("results/east_raw.png")
plt.close()

# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.

slope, intercept = np.polyfit(t,east,1)
print(slope,intercept)

# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.
trend = slope * t + intercept
residual = east - trend
plt.plot(t,residual,".",markersize=2)
plt.axhline(0, color="black")
plt.savefig("results/east_residual.png")
plt.close()
# Step 7. Print the standard deviation of east and of residual.
print(np.std(east))
print(np.std(residual))

# Step 8. Add assert checks for the slope and the residual standard deviation.


assert np.abs(np.std(residual) - 5.501) < 0.01
assert np.abs(slope - -23.817) < 0.01
print("East checks passed")

# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.

def detrend(t,x):
    t=np.array(t)
    x=np.array(x)
    slope, intercept = np.polyfit(t,x,1)
    trend = slope * t + intercept
    residual = x - trend
    
    return slope, intercept, residual

t_test1 =[0, 1, 2]
x_test1 =[1, 3, 5]


slope_h, intercept_h, residual_h = detrend(t_test1,x_test1)
print(slope_h, intercept_h, residual_h)

assert np.abs(slope_h - 2)<0.01
assert np.abs(intercept_h-1)<0.01
assert np.all(np.abs(residual_h) < 1e-9)

t_test2 = [0,1,2]
x_test2 = [1,4,5]

slope_h2, intercept_h2, residual_h2 = detrend(t_test2,x_test2)
print(slope_h2, intercept_h2, residual_h2)
print(np.std(residual_h2))
assert abs(np.std(residual_h2)-0.4714) < 0.0001




slope_e, intercept_e, residual_e = detrend(t,east)

assert abs(np.std(residual_e) - np.std(residual)) == 0



# H2. Detrend the North component with your function. Save results/north_residual.png.

north = north_mm[before]

slope_n, intercept_n, residual_n = detrend(t,north)

plt.plot(t,residual_n,".",markersize=2)
plt.axhline(0, color="black")
plt.savefig("results/north_residual.png")
plt.close()

print(slope_n,np.std(residual_n))




# H3. Divide the Lab 07 offsets by your standard deviations.

d_e = 37.706/np.std(residual_e)
d_n = 10.535/np.std(residual_n)

print(d_e,d_n)


# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.


data_c = np.loadtxt("data/CRBT.NA.tenv3", skiprows=1, usecols=(2, 8, 10))

year_c=data_c[:,0]
east_c_mm=data_c[:,1]*1000
north_c_mm=data_c[:,2]*1000

after = year_c>=2005
print(after.sum())

tc=year_c[after]
east_c=east_c_mm[after]
north_c=north_c_mm[after]

print(tc[0],tc[-1])

slope_c_east,intercept_c_east,residual_c_east = detrend(tc,east_c)
slope_c_north,intercept_c_north,residual_c_north= detrend(tc,north_c)

print(slope_c_east,slope_c_north,np.std(east_c),np.std(north_c),np.std(residual_c_east),np.std(residual_c_north))

plt.figure()

plt.plot(tc, residual_c_east, ".", markersize=2, label="east")
plt.plot(tc, residual_c_north, ".", markersize=2, label="north")

plt.axhline(0, color="black")
plt.xlabel("Year")
plt.ylabel("Residual (mm)")
plt.title("CRBT Detrended East and North Residuals")
plt.legend()

plt.savefig("results/crbt_residual.png")
plt.close()



assert abs(slope_c_east - -26.878)<0.01
assert abs(slope_c_north - 34.763)<0.01
assert abs(np.std(residual_c_east)-2.486)<0.01
assert abs(np.std(residual_c_north) - 2.842)<0.01

print("CRBT checks passed")
