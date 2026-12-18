# Calculate area and circumference

def cal_area_cercum(radius):
    PI = 3.14159
    area = PI * (radius**2)
    circumference = 2 * PI * radius
    return area , circumference

area , circumference = cal_area_cercum(5)

print(f"Area : {area:.2f}")
print(f"Circumference : {circumference:.2f}")