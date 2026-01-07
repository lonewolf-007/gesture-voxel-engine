import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *


class VoxelRenderer:
    def __init__(self, width=800, height=600):
        pygame.init()
        pygame.display.set_mode(
            (width, height),
            DOUBLEBUF | OPENGL
        )

        glEnable(GL_DEPTH_TEST)
        gluPerspective(45, (width / height), 0.1, 100.0)
        glTranslatef(0.0, 0.0, -40)

        self.rotation_y = 0

    def rotate(self, angle):
        self.rotation_y += angle

    def draw_cube(self, x, y, z, color):
        glPushMatrix()
        glTranslatef(x, y, z)
        glColor3fv([c / 255 for c in color])

        glBegin(GL_QUADS)

        vertices = [
            (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, -1),
            (1, -1, 1), (1, 1, 1), (-1, 1, 1), (-1, -1, 1)
        ]

        faces = [
            (0,1,2,3), (4,5,6,7),
            (0,1,5,4), (2,3,7,6),
            (1,2,6,5), (0,3,7,4)
        ]

        for face in faces:
            for vertex in face:
                glVertex3fv(vertices[vertex])

        glEnd()
        glPopMatrix()

    def render(self, voxels, cursor_pos):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glPushMatrix()

        glRotatef(self.rotation_y, 0, 1, 0)

        # Draw voxels
        for (x, y, z), color in voxels.items():
            self.draw_cube(x - 10, y - 10, z - 10, color)

        # Draw cursor (yellow)
        cx, cy, cz = cursor_pos
        self.draw_cube(cx - 10, cy - 10, cz - 10, (255, 255, 0))

        glPopMatrix()
        pygame.display.flip()
