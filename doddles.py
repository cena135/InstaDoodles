import sys
import time
import threading
import cv2
import numpy as np
import pyautogui
import math

# Key handling: prefer the `keyboard` package for global hooks. When it's
# unavailable use a small background thread that reads from `msvcrt` so the
# console user can press Q/Esc while the console is focused.
try:
    import keyboard
    _has_keyboard = True
except Exception:
    import msvcrt
    _has_keyboard = False

# Event that will be set when the user requests stop
stop_event = threading.Event()


if _has_keyboard:
    # Register key callbacks. These fire even when another window is focused.
    try:
        keyboard.on_press_key('esc', lambda e: stop_event.set())
        keyboard.on_press_key('q', lambda e: stop_event.set())
        keyboard.on_press_key('Q', lambda e: stop_event.set())
        print('Using global keyboard listener. Press Esc or Q to stop.')
    except Exception:
        # If callback registration fails, fall back to polling (safer fallback)
        print('keyboard module present but callback registration failed; falling back to console listener')
        _has_keyboard = False

if not _has_keyboard:
    # Start a small daemon thread that watches the console input buffer.
    def _console_listener():
        while not stop_event.is_set():
            if msvcrt.kbhit():
                ch = msvcrt.getch()
                try:
                    s = ch.decode('utf-8')
                except Exception:
                    continue
                if s.lower() == 'q' or ord(s) == 27:
                    stop_event.set()
                    break
            time.sleep(0.05)

    t = threading.Thread(target=_console_listener, daemon=True)
    t.start()
    print('Using console key listener. Focus this console and press Q or Esc to stop.')


time.sleep(5)
img = cv2.imread("fefe1.jpg")
if img is None:
    print("Image not found!")
    sys.exit(1)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
h, w = gray.shape
scale = 300 / max(h, w)
# Reduce resolution so total drawn pixels ~= 1/2 (speed x2).
# We scale by 1/sqrt(2) so width*height halves approximately.
scale_multiplier = 1.0 / math.sqrt(2.0)
scale = (300 / max(h, w)) * scale_multiplier
gray = cv2.resize(gray, (int(w*scale), int(h*scale)))
edges = cv2.Canny(gray, 100, 200)
screen_w, screen_h = pyautogui.size()
draw_w, draw_h = gray.shape[1], gray.shape[0]
# Center the drawing on screen
start_x = (screen_w - draw_w) // 2
start_y = (screen_h - draw_h) // 2
# Remove pyautogui per-call pause for max throughput
pyautogui.PAUSE = 0

# Group horizontal runs of edge pixels into single continuous drags
# This reduces the number of mouse events dramatically and should produce
# at least ~2x speedup combined with the resolution reduction above.
for y in range(draw_h):
    if stop_event.is_set():
        break
    x = 0
    while x < draw_w:
        # fast-skip non-edges
        if edges[y, x] == 0:
            x += 1
            continue

        # start of run
        x0 = x
        x += 1
        while x < draw_w and edges[y, x] != 0:
            x += 1
        x1 = x - 1

        sx = start_x + x0
        sy = start_y + y
        ex = start_x + x1
        ey = start_y + y

        try:
            if sx == ex:
                # single-pixel: click
                pyautogui.click(sx, sy)
            else:
                # continuous stroke across the run
                pyautogui.moveTo(sx, sy, duration=0)
                pyautogui.mouseDown()
                pyautogui.moveTo(ex, ey, duration=0)
                pyautogui.mouseUp()
        except pyautogui.FailSafeException:
            print('PyAutoGUI failsafe triggered — stopping')
            stop_event.set()
            break

        # occasional stop check
        if x % 64 == 0 and stop_event.is_set():
            break

if stop_event.is_set():
    print('Stopped by user key press.')
else:
    print('Drawing completed.')
