"""Background launcher: runs Main.py's check loop without a terminal window.

All configuration lives in Main.py.
"""
import ctypes

import Main

ctypes.windll.user32.MessageBoxW(
    0,
    f"Class Checker is now running in the background.\n\n"
    f"Watching: {Main.SUBJECT} {Main.watch_summary()}\n"
    f"College: {Main.COLLEGE}\n"
    f"Term: {Main.TERM}\n"
    f"Checking every ~{Main.CHECK_INTERVAL_SECONDS // 60} minutes.\n\n"
    f"You will be alerted when a seat opens.\n"
    f"To stop: end 'pythonw.exe' in Task Manager.",
    "Class Checker Started",
    0x40,
)
Main.main()
