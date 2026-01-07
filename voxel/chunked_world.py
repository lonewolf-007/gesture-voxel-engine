class VoxelChunk:
    def __init__(self):
        self.voxels = {}      # (lx,ly,lz) -> color
        self.dirty = True

    def mark_dirty(self):
        self.dirty = True


class ChunkedVoxelWorld:
    CHUNK_SIZE = 16

    def __init__(self):
        self.chunks = {}  # (cx,cy,cz) -> VoxelChunk

    def _chunk_coords(self, x, y, z):
        return (
            x // self.CHUNK_SIZE,
            y // self.CHUNK_SIZE,
            z // self.CHUNK_SIZE
        )

    def _local_coords(self, x, y, z):
        return (
            x % self.CHUNK_SIZE,
            y % self.CHUNK_SIZE,
            z % self.CHUNK_SIZE
        )

    def _get_chunk(self, cx, cy, cz):
        key = (cx, cy, cz)
        if key not in self.chunks:
            self.chunks[key] = VoxelChunk()
        return self.chunks[key]

    # ======================
    # PUBLIC API
    # ======================

    def add_voxel(self, position, color):
        x, y, z = position
        cx, cy, cz = self._chunk_coords(x, y, z)
        lx, ly, lz = self._local_coords(x, y, z)

        chunk = self._get_chunk(cx, cy, cz)
        chunk.voxels[(lx, ly, lz)] = color
        chunk.mark_dirty()

    def remove_voxel(self, position):
        x, y, z = position
        cx, cy, cz = self._chunk_coords(x, y, z)
        lx, ly, lz = self._local_coords(x, y, z)

        key = (cx, cy, cz)
        if key in self.chunks:
            chunk = self.chunks[key]
            if (lx, ly, lz) in chunk.voxels:
                del chunk.voxels[(lx, ly, lz)]
                chunk.mark_dirty()

    def voxel_count(self):
        return sum(len(chunk.voxels) for chunk in self.chunks.values())
