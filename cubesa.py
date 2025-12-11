def cubesa(CubeSide):
    area = (CubeSide**2) * 6
    return area

def cubev(CubeSide):
    cube_volume = CubeSide**3
    return cube_volume

CubeSide = float(input("Enter cube's side length: "))
surfaceArea = cubesa(CubeSide)
Volume = cubev(CubeSide)
print("The surface area of the cube is: ", round(surfaceArea, 2))
print("The volume of the cube is: ", round(Volume, 2))



    
