x_coord = [23, 7, 3]
y_coord = [2, -14, 8]

# output =
        # (23, 2)
        # (7, -14)
        # (3, 8)
        
coordinates = [(x, y) for x, y, in zip(x_coord, y_coord)]
print(coordinates)

for coord in coordinates:
    print(coord)