# Blender script for 3D flight path visualization
import bpy

def draw_route_3d(route, name="FlightPath"):
    for i in range(len(route)-1):
        start = route[i]
        end = route[i+1]
        bpy.ops.mesh.primitive_cylinder_add(
            radius=0.02,
            depth=1,
            location=((start[0]+end[0])/2, (start[1]+end[1])/2, (start[2]+end[2])/2)
        )

if __name__ == "__main__":
    # Example 3D route
    sample_route = [(0,0,0),(1,2,0.5),(2,3,1)]
    draw_route_3d(sample_route)