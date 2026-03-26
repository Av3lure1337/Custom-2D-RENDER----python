import numpy as np
import ctypes
from ctypes import wintypes
import threading
import time
import sys

LPVOID = ctypes.c_void_p
DWORD = ctypes.c_ulong
WORD = ctypes.c_ushort
BYTE = ctypes.c_ubyte
LONG = ctypes.c_long
INT = ctypes.c_int
UINT = ctypes.c_uint
BOOL = ctypes.c_int
WPARAM = ctypes.c_size_t
LPARAM = ctypes.c_ssize_t
LRESULT = ctypes.c_ssize_t
HANDLE = ctypes.c_void_p
HINSTANCE = HANDLE
HMODULE = HANDLE
HCURSOR = HANDLE
HICON = HANDLE
HBRUSH = HANDLE
HGDIOBJ = HANDLE
HDC = HANDLE
HWND = HANDLE
HMENU = HANDLE
LPCWSTR = ctypes.c_wchar_p

def MAKEINTRESOURCE(i):
    return ctypes.cast(ctypes.c_void_p(i & 0xFFFF), LPCWSTR)

class RGBQUAD(ctypes.Structure):
    _fields_ = [("rgbBlue", BYTE), ("rgbGreen", BYTE), ("rgbRed", BYTE), ("rgbReserved", BYTE)]

class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ("biSize", DWORD), ("biWidth", LONG), ("biHeight", LONG),
        ("biPlanes", WORD), ("biBitCount", WORD), ("biCompression", DWORD),
        ("biSizeImage", DWORD), ("biXPelsPerMeter", LONG), ("biYPelsPerMeter", LONG),
        ("biClrUsed", DWORD), ("biClrImportant", DWORD),
    ]

class BITMAPINFO(ctypes.Structure):
    _fields_ = [("bmiHeader", BITMAPINFOHEADER), ("bmiColors", RGBQUAD * 1)]

class POINT(ctypes.Structure):
    _fields_ = [("x", LONG), ("y", LONG)]

class MSG(ctypes.Structure):
    _fields_ = [
        ("hwnd", HWND), ("message", UINT), ("wParam", WPARAM), ("lParam", LPARAM),
        ("time", DWORD), ("pt", POINT),
    ]

class RECT(ctypes.Structure):
    _fields_ = [("left", LONG), ("top", LONG), ("right", LONG), ("bottom", LONG)]

class PAINTSTRUCT(ctypes.Structure):
    _fields_ = [
        ("hdc", HDC), ("fErase", BOOL), ("rcPaint", RECT),
        ("fRestore", BOOL), ("fIncUpdate", BOOL), ("rgbReserved", BYTE * 32),
    ]

WNDPROC = ctypes.WINFUNCTYPE(LRESULT, HWND, UINT, WPARAM, LPARAM)

class WNDCLASSW(ctypes.Structure):
    _fields_ = [
        ("style", UINT), ("lpfnWndProc", WNDPROC), ("cbClsExtra", INT), ("cbWndExtra", INT),
        ("hInstance", HINSTANCE), ("hIcon", HICON), ("hCursor", HCURSOR),
        ("hbrBackground", HBRUSH), ("lpszMenuName", LPCWSTR), ("lpszClassName", LPCWSTR),
    ]

CW_USEDEFAULT = -2147483648
WS_OVERLAPPEDWINDOW = 0x00CF0000
WS_VISIBLE = 0x10000000
SRCCOPY = 0x00CC0020
WM_DESTROY = 0x0002
WM_PAINT = 0x000F
WM_CLOSE = 0x0010
WM_TIMER = 0x0113
IDC_ARROW = 32512
CS_HREDRAW = 0x0002
CS_VREDRAW = 0x0001
SW_SHOW = 5

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
kernel32 = ctypes.windll.kernel32

user32.DefWindowProcW.argtypes = [HWND, UINT, WPARAM, LPARAM]; user32.DefWindowProcW.restype = LRESULT
user32.RegisterClassW.argtypes = [ctypes.POINTER(WNDCLASSW)]; user32.RegisterClassW.restype = WORD
user32.CreateWindowExW.argtypes = [DWORD, LPCWSTR, LPCWSTR, DWORD, INT, INT, INT, INT, HWND, HMENU, HINSTANCE, LPVOID]; user32.CreateWindowExW.restype = HWND
user32.ShowWindow.argtypes = [HWND, INT]; user32.ShowWindow.restype = BOOL
user32.UpdateWindow.argtypes = [HWND]; user32.UpdateWindow.restype = BOOL
user32.GetMessageW.argtypes = [ctypes.POINTER(MSG), HWND, UINT, UINT]; user32.GetMessageW.restype = BOOL
user32.TranslateMessage.argtypes = [ctypes.POINTER(MSG)]; user32.TranslateMessage.restype = BOOL
user32.DispatchMessageW.argtypes = [ctypes.POINTER(MSG)]; user32.DispatchMessageW.restype = LRESULT
user32.PostQuitMessage.argtypes = [INT]
user32.LoadCursorW.argtypes = [HINSTANCE, LPCWSTR]; user32.LoadCursorW.restype = HCURSOR
user32.BeginPaint.argtypes = [HWND, ctypes.POINTER(PAINTSTRUCT)]; user32.BeginPaint.restype = HDC
user32.EndPaint.argtypes = [HWND, ctypes.POINTER(PAINTSTRUCT)]; user32.EndPaint.restype = BOOL
user32.InvalidateRect.argtypes = [HWND, ctypes.POINTER(RECT), BOOL]; user32.InvalidateRect.restype = BOOL
user32.SetTimer.argtypes = [HWND, UINT, UINT, LPVOID]; user32.SetTimer.restype = UINT
user32.DestroyWindow.argtypes = [HWND]; user32.DestroyWindow.restype = BOOL

gdi32.CreateCompatibleDC.argtypes = [HDC]; gdi32.CreateCompatibleDC.restype = HDC
gdi32.DeleteDC.argtypes = [HDC]; gdi32.DeleteDC.restype = BOOL
gdi32.SelectObject.argtypes = [HDC, HGDIOBJ]; gdi32.SelectObject.restype = HGDIOBJ
gdi32.DeleteObject.argtypes = [HGDIOBJ]; gdi32.DeleteObject.restype = BOOL
gdi32.StretchDIBits.argtypes = [HDC, INT, INT, INT, INT, INT, INT, INT, INT, LPVOID, ctypes.POINTER(BITMAPINFO), UINT, DWORD]; gdi32.StretchDIBits.restype = INT

kernel32.GetModuleHandleW.argtypes = [LPCWSTR]; kernel32.GetModuleHandleW.restype = HINSTANCE

g_engine_instance = None
g_buffer_ptr = None
g_width = 800
g_height = 600
g_hwnd = None

def wnd_proc(hwnd, msg, wParam, lParam):
    global g_engine_instance
    if msg == WM_DESTROY:
        user32.PostQuitMessage(0)
        return 0
    elif msg == WM_PAINT:
        ps = PAINTSTRUCT()
        hdc = user32.BeginPaint(hwnd, ctypes.byref(ps))
        if g_engine_instance and g_buffer_ptr is not None:
            bmi = BITMAPINFO()
            bmi.bmiHeader.biSize = ctypes.sizeof(BITMAPINFOHEADER)
            bmi.bmiHeader.biWidth = g_width
            bmi.bmiHeader.biHeight = -g_height
            bmi.bmiHeader.biPlanes = 1
            bmi.bmiHeader.biBitCount = 24
            bmi.bmiHeader.biCompression = 0
            gdi32.StretchDIBits(hdc, 0, 0, g_width, g_height, 0, 0, g_width, g_height, g_buffer_ptr, ctypes.byref(bmi), 0, SRCCOPY)
        user32.EndPaint(hwnd, ctypes.byref(ps))
        return 0
    elif msg == WM_CLOSE:
        user32.DestroyWindow(hwnd)
        return 0
    return user32.DefWindowProcW(hwnd, msg, wParam, lParam)

class RevolverEngine:
    def __init__(self, width, height):
        global g_engine_instance, g_width, g_height
        g_width = width; g_height = height; g_engine_instance = self
        self.width = width; self.height = height
        self.framebuffer = np.zeros((height, width, 3), dtype=np.uint8)
        self.buffer_ptr = self.framebuffer.ctypes.data_as(ctypes.c_void_p)
        global g_buffer_ptr; g_buffer_ptr = self.buffer_ptr
        self.max_objects = 2000
        self.obj_x = np.zeros(self.max_objects, dtype=np.float32)
        self.obj_y = np.zeros(self.max_objects, dtype=np.float32)
        self.obj_vx = np.zeros(self.max_objects, dtype=np.float32)
        self.obj_vy = np.zeros(self.max_objects, dtype=np.float32)
        self.obj_w = np.zeros(self.max_objects, dtype=np.int32)
        self.obj_h = np.zeros(self.max_objects, dtype=np.int32)
        self.obj_color = np.zeros((self.max_objects, 3), dtype=np.uint8)
        self.obj_count = 0
        self.running = True
        self.last_time = time.perf_counter()
        self.fps = 0
        self.frame_count = 0
        self.fps_timer = 0
        self.hwnd = None

    def spawn_object(self, x, y, vx, vy, w, h, color_bgr):
        if self.obj_count >= self.max_objects: return
        idx = self.obj_count
        self.obj_x[idx] = x; self.obj_y[idx] = y; self.obj_vx[idx] = vx; self.obj_vy[idx] = vy
        self.obj_w[idx] = w; self.obj_h[idx] = h; self.obj_color[idx] = color_bgr
        self.obj_count += 1

    def update_physics(self, dt):
        if self.obj_count == 0: return
        count = self.obj_count
        self.obj_x[:count] += self.obj_vx[:count] * dt
        self.obj_y[:count] += self.obj_vy[:count] * dt
        mask_left = self.obj_x[:count] < 0
        mask_right = self.obj_x[:count] + self.obj_w[:count] > self.width
        mask_top = self.obj_y[:count] < 0
        mask_bottom = self.obj_y[:count] + self.obj_h[:count] > self.height
        self.obj_vx[:count][mask_left | mask_right] *= -1
        self.obj_vy[:count][mask_top | mask_bottom] *= -1
        self.obj_x[:count][mask_left] = 0
        self.obj_x[:count][mask_right] = self.width - self.obj_w[:count][mask_right]
        self.obj_y[:count][mask_top] = 0
        self.obj_y[:count][mask_bottom] = self.height - self.obj_h[:count][mask_bottom]

    def render(self):
        self.framebuffer[:, :] = (35, 20, 20)
        count = self.obj_count
        if count == 0: return
        xs = self.obj_x[:count].astype(np.int32)
        ys = self.obj_y[:count].astype(np.int32)
        ws = self.obj_w[:count]; hs = self.obj_h[:count]; colors = self.obj_color[:count]
        for i in range(count):
            x, y, w, h = xs[i], ys[i], ws[i], hs[i]
            if x >= self.width or y >= self.height or x + w <= 0 or y + h <= 0: continue
            x0, y0 = max(0, x), max(0, y)
            x1, y1 = min(self.width, x + w), min(self.height, y + h)
            if x0 < x1 and y0 < y1:
                self.framebuffer[y0:y1, x0:x1] = colors[i]

    def game_thread_func(self):
        timeout = 5.0; start = time.perf_counter()
        while self.hwnd is None and (time.perf_counter() - start) < timeout:
            time.sleep(0.01)
        if self.hwnd is None:
            self.running = False; return
        timer_id = 1
        user32.SetTimer(self.hwnd, timer_id, 16, None)
        while self.running:
            now = time.perf_counter()
            dt = now - self.last_time
            self.last_time = now
            if dt > 0.1: dt = 0.1
            self.update_physics(dt)
            self.render()
            user32.InvalidateRect(self.hwnd, None, False)
            self.frame_count += 1
            if now - self.fps_timer >= 1.0:
                self.fps = self.frame_count; self.frame_count = 0; self.fps_timer = now
                sys.stdout.write(f"\rFPS: {self.fps}")
                sys.stdout.flush()
            elapsed = time.perf_counter() - now
            if elapsed < 0.016:
                time.sleep(0.016 - elapsed)

    def window_thread_func(self):
        global g_hwnd
        wc = WNDCLASSW()
        wc.style = CS_HREDRAW | CS_VREDRAW
        self.wnd_proc_ref = WNDPROC(wnd_proc)
        wc.lpfnWndProc = self.wnd_proc_ref
        wc.cbClsExtra = 0; wc.cbWndExtra = 0
        wc.hInstance = kernel32.GetModuleHandleW(None)
        wc.hIcon = 0
        wc.hCursor = user32.LoadCursorW(None, MAKEINTRESOURCE(IDC_ARROW))
        wc.hbrBackground = 0
        wc.lpszMenuName = ""; wc.lpszClassName = "RevolverTeamClass"
        atom = user32.RegisterClassW(ctypes.byref(wc))
        if not atom:
            error = ctypes.get_last_error()
            raise ctypes.WinError(error)
        hwnd = user32.CreateWindowExW(0, "RevolverTeamClass", "revolveteam.ru",
            WS_OVERLAPPEDWINDOW | WS_VISIBLE, CW_USEDEFAULT, CW_USEDEFAULT, self.width, self.height,
            0, 0, wc.hInstance, 0)
        if not hwnd:
            error = ctypes.get_last_error()
            raise ctypes.WinError(error)
        self.hwnd = hwnd; g_hwnd = hwnd
        user32.ShowWindow(hwnd, SW_SHOW)
        user32.UpdateWindow(hwnd)
        msg = MSG()
        while self.running:
            ret = user32.GetMessageW(ctypes.byref(msg), None, 0, 0)
            if ret == 0: break
            if ret == -1: break
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))
        self.running = False

    def run(self):
        game_thread = threading.Thread(target=self.game_thread_func, daemon=True)
        game_thread.start()
        self.window_thread_func()
        game_thread.join(timeout=1.0)

if __name__ == "__main__":
    engine = RevolverEngine(800, 600)
    for i in range(1000):
        w, h = np.random.randint(10, 40), np.random.randint(10, 40)
        x = np.random.randint(0, 800 - w)
        y = np.random.randint(0, 600 - h)
        vx = np.random.uniform(-400, 400)
        vy = np.random.uniform(-400, 400)
        color = np.random.randint(50, 255, size=3, dtype=np.uint8) 
        engine.spawn_object(x, y, vx, vy, w, h, color)
    engine.run()
