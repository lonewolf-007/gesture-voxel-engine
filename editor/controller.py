class EditorController:
    """
    Controller now ONLY sends commands
    Actual world logic is in VoxelSystem
    """

    def __init__(self, voxel_system, cursor):
        self.voxel_system = voxel_system
        self.cursor = cursor

    def add_voxel(self):
        self.voxel_system.add_voxel(self.cursor.position())

    def delete_voxel(self):
        self.voxel_system.remove_voxel(self.cursor.position())
