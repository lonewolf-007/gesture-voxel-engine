from voxel.chunked_world import ChunkedVoxelWorld
from render.chunk_renderer import ChunkRenderCache


class VoxelSystem:
    def __init__(self):
        self.world = ChunkedVoxelWorld()
        self.active_color = (255, 0, 0)
        self.render_cache = ChunkRenderCache()

    def set_color(self, color):
        self.active_color = color

    def add_voxel(self, position):
        self.world.add_voxel(position, self.active_color)
        self._mark_dirty(position)

    def remove_voxel(self, position):
        self.world.remove_voxel(position)
        self._mark_dirty(position)

    def _mark_dirty(self, position):
        x, y, z = position
        cs = self.world.CHUNK_SIZE
        chunk_key = (x // cs, y // cs, z // cs)
        self.render_cache.mark_dirty(chunk_key)

    def voxel_count(self):
        return self.world.voxel_count()

    # 🔥 THIS IS WHAT RENDERER USES
    def get_render_voxels(self):
        for key, chunk in self.world.chunks.items():
            if chunk.dirty:
                cx, cy, cz = key
                voxel_dict = {}

                for (lx, ly, lz), color in chunk.voxels.items():
                    gx = cx * self.world.CHUNK_SIZE + lx
                    gy = cy * self.world.CHUNK_SIZE + ly
                    gz = cz * self.world.CHUNK_SIZE + lz
                    voxel_dict[(gx, gy, gz)] = color

                self.render_cache.update_chunk(key, voxel_dict)
                chunk.dirty = False

        return self.render_cache.get_all_voxels()
