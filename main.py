import cv2
import time
import pygame

from gestures.gesture_classifier import GestureClassifier
from gestures.gesture_smoother import GestureSmoother

from editor.modes import EditorMode
from editor.colors import ColorPalette
from editor.ui_state import UIState
from utils.fps import FPSCounter
import config

from voxel.cursor import Cursor3D
from editor.controller import EditorController

from export.obj_exporter import export_obj
from render.renderer import VoxelRenderer

# INDUSTRY SYSTEMS
from core.systems.input_system import InputSystem
from core.systems.gesture_system import GestureSystem, GestureEvent
from core.systems.cursor_system import CursorSystem
from core.systems.voxel_system import VoxelSystem

from voxel.chunked_serializer import save_chunked_world, load_chunked_world


# ===============================
# INITIALIZATION
# ===============================

# Input System (Camera isolated)
input_system = InputSystem(camera_index=0)

# Gesture pipeline
classifier = GestureClassifier()
smoother = GestureSmoother(config.SMOOTHING_WINDOW)
gesture_system = GestureSystem(hold_time=0.4)

fps_counter = FPSCounter()

# Core Engine (Chunked)
voxel_system = VoxelSystem()

cursor = Cursor3D(size=20)
cursor_system = CursorSystem(cursor)

controller = EditorController(voxel_system, cursor)

# Phase 4–5 Add-ons
palette = ColorPalette()
ui_state = UIState.BUILD

# Renderer
renderer = VoxelRenderer()

mode = EditorMode.IDLE
running = True


# ===============================
# MAIN LOOP
# ===============================

while running:

    # ---------- OPENGL EVENTS ----------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ---------- INPUT SYSTEM ----------
    frame, landmarks = input_system.read()
    if frame is None:
        break

    gesture = "NONE"
    event_type = None

    if landmarks:
        # ----- CLASSIFY → SMOOTH → STATE MACHINE -----
        raw = classifier.classify(landmarks)
        smoothed = smoother.update(raw)
        gesture, event_type = gesture_system.update(smoothed)

        # ---------- CURSOR X-Y ----------
        ix, iy, _ = landmarks[8]
        cursor_system.update_xy_from_normalized(ix, iy)

        # ---------- CURSOR Z ----------
        mz = landmarks[12][1]
        if mz < 0.35:
            cursor_system.update_depth(1)
        elif mz > 0.65:
            cursor_system.update_depth(-1)

        # ---------- ENTER EVENTS ----------
        if event_type == GestureEvent.ENTER:

            if ui_state == UIState.BUILD:

                if gesture == "INDEX":
                    mode = EditorMode.ADD
                    controller.add_voxel()

                elif gesture == "FIST":
                    mode = EditorMode.DELETE
                    controller.delete_voxel()

                elif gesture == "PINCH":
                    mode = EditorMode.COLOR
                    voxel_system.set_color(palette.next())

            if gesture == "TWO_FINGER":
                mode = EditorMode.ROTATE

            elif gesture == "OPEN_PALM":
                mode = EditorMode.IDLE

        # ---------- HOLD EVENTS ----------
        if event_type == GestureEvent.HOLD:
            if gesture == "TWO_FINGER":
                renderer.rotate(1.0)

        # ---------- EXIT EVENTS ----------
        if event_type == GestureEvent.EXIT:
            mode = EditorMode.IDLE

    # ---------- FPS ----------
    fps = fps_counter.update()

    # ---------- HUD ----------
    cv2.putText(frame, f"Gesture : {gesture} ({event_type})",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                0.9, (0, 255, 0), 2)

    cv2.putText(frame, f"Mode    : {mode}",
                (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                0.9, (255, 200, 0), 2)

    cv2.putText(frame, f"UI      : {ui_state}",
                (20, 120), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (200, 255, 200), 2)

    cv2.putText(frame, f"Cursor  : {cursor_system.position()}",
                (20, 160), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (180, 180, 255), 2)

    cv2.putText(frame, f"Voxels  : {voxel_system.voxel_count()}",
                (20, 200), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255, 180, 180), 2)

    cv2.putText(frame, f"Color   : {voxel_system.active_color}",
                (20, 240), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, voxel_system.active_color, 2)

    cv2.putText(frame, f"PRO     : {config.PRO_MODE}",
                (20, 280), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255, 200, 255), 2)

    cv2.putText(frame, f"FPS     : {fps}",
                (20, 320), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255, 255, 255), 2)

    cv2.imshow("Gesture Input", frame)

    # ---------- RENDER (DIRTY-CHUNK OPTIMIZED) ----------
    renderer.render(voxel_system.get_render_voxels(),
                    cursor_system.position())

    # ---------- KEYBOARD SHORTCUTS ----------
    key = cv2.waitKey(1) & 0xFF

    if key == 27:
        break

    elif key == ord('s'):
        save_chunked_world(voxel_system)
        print("Chunked world saved")

    elif key == ord('l'):
        load_chunked_world(voxel_system)
        print("Chunked world loaded")

    elif key == ord('m'):
        ui_state = UIState.VIEW if ui_state == UIState.BUILD else UIState.BUILD
        print("UI MODE:", ui_state)

    elif key == ord('p'):
        config.PRO_MODE = not config.PRO_MODE
        print("PRO MODE:", config.PRO_MODE)

    elif key == ord('e') and config.PRO_MODE:
        export_obj(voxel_system.get_render_voxels())
        print("OBJ Exported")


# ===============================
# CLEANUP
# ===============================

input_system.release()
cv2.destroyAllWindows()
pygame.quit()
