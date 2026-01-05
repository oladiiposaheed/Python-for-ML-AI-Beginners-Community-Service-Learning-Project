# Plane shape: Triangle, rectangle Sqaure, trapezium, circle e.t.c

length_rec = float(input('Enter length of the rectangle: '))
breadth_rec = float(input('Enter breadth of the rectangle: '))
length_sq = float(input('Enter length of square: '))
base_tri = float(input('Enter the base of the triangle: '))
height_tri = float(input('Enter the height of the triangle: '))
base1_trapz = float(input('Enter the shorter base of a trapezium: '))
base2_trapz = float(input('Enter the longer base of a trapezium: '))
height_trapz = float(input('Enter the height of the trapezium: '))
radius_cir = base1_trapz = float(input('Enter the radius of a circle: '))

shape_names = ['Rectangle', 'Square', 'Triangle', 'Trapezium', 'Circle']
shape_dims = [
    (length_rec, breadth_rec), 
    (length_sq,),
    (base_tri, height_tri), 
    (base1_trapz, base2_trapz, height_trapz),
    (radius_cir,)  
]

areas = []

# Loop through each shape and its dimensions
for name, dims in zip(shape_names, shape_dims):
    #print(name, dims)
    if name == 'Rectangle':
        areas += [dims[0] * dims[1]]
    
    elif name == 'Square':
        areas += [dims[0] ** 2]
    
    elif name == 'Triangle':
        areas += [0.5 * dims[0] * dims[1]]
        
    elif name == 'Trapezium':
        areas += [0.5 * (dims[0] + dims[1]) * dims[2]]
        
    elif name == 'Circle':
        areas += [3.143 * dims[0] ** 2]
        
for shape, area in zip(shape_names, areas):
    print(f'{shape}, Area: {area:.2f} square cm')
        
    
        

