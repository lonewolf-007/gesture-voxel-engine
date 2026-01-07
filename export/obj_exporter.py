def export_obj(voxels, path="model.obj"):
    vertices = []
    faces = []
    v_offset = 1

    for (x, y, z), _ in voxels.items():
        cube_vertices = [
            (x, y, z), (x+1, y, z), (x+1, y+1, z), (x, y+1, z),
            (x, y, z+1), (x+1, y, z+1), (x+1, y+1, z+1), (x, y+1, z+1)
        ]

        cube_faces = [
            (1,2,3,4), (5,6,7,8),
            (1,2,6,5), (3,4,8,7),
            (2,3,7,6), (1,4,8,5)
        ]

        vertices.extend(cube_vertices)
        faces.extend([(a+v_offset-1, b+v_offset-1, c+v_offset-1, d+v_offset-1)
                      for a,b,c,d in cube_faces])
        v_offset += 8

    with open(path, "w") as f:
        for v in vertices:
            f.write(f"v {v[0]} {v[1]} {v[2]}\n")
        for face in faces:
            f.write(f"f {' '.join(map(str, face))}\n")
