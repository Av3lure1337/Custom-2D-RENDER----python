##🇷🇺 Русская версия##

##🎨 Custom 2D Render (Python)##

    Мини движок 2D графики и физики на чистом Python: NumPy + Win32 API, без pygame и сторонних библиотек.

Python 3.x | NumPy | Windows | MIT License
✨ Что это

Учебный 2D движок, который показывает, как работает графика под капотом:

🖼️ Свой фреймбуфер (numpy массив H×W×3, BGR)
🪟 Своё окно (Win32 API через ctypes, без pygame)
🎨 Вывод через GDI (StretchDIBits, 24 битный DIB)
⚡ Векторизованная физика (движение и отскоки на NumPy масках)
🧵 Два потока (игровой цикл и оконный цикл)
📊 FPS счётчик прямо в консоли
🚀 Запуск

    Клонируй репозиторий: git clone https://github.com/Av3lure1337/Custom-2D-RENDER----python.git

    Перейди в папку: cd Custom-2D-RENDER----python

    Установи зависимость: pip install numpy

    Запусти движок: python Render.py

Откроется окно 800×600 с 1000 цветных прямоугольников, которые летают и отскакивают от стен. В консоли обновляется FPS.


##🇬🇧 English version##
##🎨 Custom 2D Render (Python)##

    A tiny 2D graphics and physics engine written in pure Python: NumPy + Win32 API, no pygame or third party libraries.

Python 3.x | NumPy | Windows | MIT License
✨ What is it

An educational 2D engine that shows how graphics work under the hood:

🖼️ Custom framebuffer (NumPy array H×W×3, BGR)
🪟 Custom window (Win32 API via ctypes, no pygame)
🎨 Output through GDI (StretchDIBits, 24 bit DIB)
⚡ Vectorized physics (movement and bouncing via NumPy masks)
🧵 Two threads (game loop and window loop)
📊 FPS counter right in the console
🚀 Getting started

    Clone the repository: git clone https://github.com/Av3lure1337/Custom-2D-RENDER----python.git

    Change directory: cd Custom-2D-RENDER----python

    Install the dependency: pip install numpy

    Run the engine: python Render.py

A 800×600 window opens with 1000 colored rectangles flying around and bouncing off the walls. FPS is updated in the console.
