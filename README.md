Custom 2D Render (Python)

    Мини движок 2D графики и физики на чистом Python: NumPy + Win32 API, без pygame и сторонних библиотек.

https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white
https://img.shields.io/badge/NumPy-required-013243?logo=numpy&logoColor=white
https://img.shields.io/badge/Platform-Windows-lightgrey?logo=windows
https://img.shields.io/badge/License-MIT-green.svg
✨ Что это

Учебный 2D движок, который показывает, как работает графика под капотом:

    🖼️ Свой фреймбуфер (numpy массив H×W×3, BGR)

    🪟 Своё окно (Win32 API через ctypes, без pygame)

    🎨 Вывод через GDI (StretchDIBits, 24 битный DIB)

    ⚡ Векторизованная физика (движение и отскоки на NumPy масках)

    🧵 Два потока (игровой цикл и оконный цикл)

    📊 FPS счётчик прямо в консоли

🚀 Запуск

Установка и старт:

    Клонируй репозиторий: git clone https://github.com/Av3lure1337/Custom-2D-RENDER----python.git

    Перейди в папку: cd Custom-2D-RENDER----python

    Установи зависимость: pip install numpy

    Запусти движок: python Render.py

Откроется окно 800×600 с 1000 цветных прямоугольников, которые летают и отскакивают от стен. В консоли будет обновляться FPS.
🧠 Как устроено
Часть	Что делает

RevolverEngine:	Фреймбуфер, массивы объектов, физика, рендер
spawn_object():	Добавить прямоугольник: позиция, скорость, размер, цвет
update_physics():	Движение и отскоки от границ (векторизовано)
render():	Заливка фона и отрисовка объектов в буфер
window_thread_func()	Создаёт окно и крутит GetMessageW
game_thread_func()	Игровой цикл: физика, рендер, InvalidateRect
WM_PAINT	Копирует буфер на экран через StretchDIBits
