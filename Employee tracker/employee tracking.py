import os
import time
import cv2
import threading
from pathlib import Path
from datetime import datetime
from pynput import keyboard

CAPTURE_DIR = "captures"
IDLE_SECONDS = 10  # Idle threshold before countdown
COUNTDOWN_SECONDS = 5  # Countdown before capture


class EmployeeTracker:
    def __init__(self):
        self.employee_id = None
        self.last_activity_time = time.time()
        self.active_time = 0
        self.idle_time = 0
        self.screenshots_taken = 0
        self.lock = threading.Lock()
        self.session_start = time.time()
        self.ensure_dirs()
        self.running = True

    def ensure_dirs(self):
        Path(CAPTURE_DIR).mkdir(parents=True, exist_ok=True)

    def capture_image(self):
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("❌ Could not open camera.")
            return
        for _ in range(2):
            cap.read()  # warm-up frames
        ret, frame = cap.read()
        cap.release()
        if not ret:
            print("❌ Failed to capture frame.")
            return
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{CAPTURE_DIR}/idle_{self.employee_id or 'unknown'}_{ts}.jpg"
        cv2.imwrite(filename, frame)
        self.screenshots_taken += 1
        print(f"\n📷 Captured: {filename}")

    def on_key_press(self, key):
        with self.lock:
            now = time.time()
            self.active_time += now - self.last_activity_time
            self.last_activity_time = now
        try:
            if hasattr(key, "char") and key.char is not None:
                print(f"Key pressed: {key.char}")
            else:
                print(f"Key pressed: {key}")
        except:
            print(f"Key pressed: {key}")

        if getattr(key, "char", None) == 'q':
            self.running = False
            return False

    def run(self):
        self.employee_id = input("Enter Employee Name/ID: ").strip() or None
        print("\n▶ Tracking started.")
        print("   - Press any key to log activity.")
        print("   - Idle for 10s → 5s countdown → webcam capture.")
        print("   - Press 'q' to stop.\n")

        listener = keyboard.Listener(on_press=self.on_key_press)
        listener.start()

        try:
            while self.running:
                time.sleep(1)
                with self.lock:
                    idle_for = time.time() - self.last_activity_time

                if idle_for >= IDLE_SECONDS:
                    print(f"\n💤 Idle detected for {IDLE_SECONDS}s → starting countdown...")
                    for i in range(COUNTDOWN_SECONDS, 0, -1):
                        print(f"\r📸 Capturing in {i}...", end="", flush=True)
                        time.sleep(1)
                        with self.lock:
                            # If activity detected during countdown → cancel
                            if time.time() - self.last_activity_time < IDLE_SECONDS:
                                print("\r✅ Activity detected, capture canceled.")
                                break
                    else:
                        self.capture_image()
                        with self.lock:
                            self.last_activity_time = time.time()
                else:
                    self.active_time += 1
        except KeyboardInterrupt:
            self.running = False
        finally:
            listener.stop()
            self.show_summary()

    def show_summary(self):
        self.idle_time = (time.time() - self.session_start) - self.active_time
        total_time = time.time() - self.session_start
        print("\n\n===== SESSION SUMMARY =====")
        print(f"Session ended for {self.employee_id or 'Unknown'}")
        print(f"Total time: {self.format_time(total_time)}")
        print(f"Active time: {self.format_time(self.active_time)}")
        print(f"Idle time: {self.format_time(self.idle_time)}")
        print(f"Screenshots taken: {self.screenshots_taken}")
        print("===========================")

    @staticmethod
    def format_time(seconds):
        m, s = divmod(int(seconds), 60)
        h, m = divmod(m, 60)
        return f"{h}h {m}m {s}s"


if __name__ == "__main__":
    EmployeeTracker().run()
















# import time
# import cv2
# import threading
# from pathlib import Path
# from datetime import datetime
# from pynput import keyboard

# CAPTURE_DIR = "captures"
# COUNTDOWN_SECONDS = 10  # Direct countdown duration

# class EmployeeTracker:
#     def __init__(self):
#         self.employee_id = None
#         self.lock = threading.Lock()
#         self.last_activity_time = time.time()
#         self.stop_countdown = False
#         self.ensure_dirs()

#     # Create capture folder
#     def ensure_dirs(self):
#         Path(CAPTURE_DIR).mkdir(parents=True, exist_ok=True)

#     # Capture image from webcam
#     def capture_image(self):
#         cap = cv2.VideoCapture(0)
#         if not cap.isOpened():
#             print("\n❌ Could not open camera.")
#             return
#         for _ in range(2):  # warm-up frames
#             cap.read()
#         ret, frame = cap.read()
#         cap.release()
#         if not ret:
#             print("\n❌ Failed to capture frame.")
#             return
#         ts = datetime.now().strftime("%Y%m%d_%H%M%S")
#         filename = f"{CAPTURE_DIR}/idle_{self.employee_id or 'unknown'}_{ts}.jpg"
#         cv2.imwrite(filename, frame)
#         print(f"\n📷 Captured: {filename}")

#     # Key press detection
#     def on_key_press(self, key):
#         with self.lock:
#             self.stop_countdown = True
#             self.last_activity_time = time.time()

#         try:
#             if hasattr(key, "char") and key.char is not None:
#                 key_text = key.char
#             else:
#                 key_text = str(key)
#         except Exception:
#             key_text = str(key)

#         print(f"\nKey pressed: {key_text}")

#         if getattr(key, "char", None) == 'q':
#             return False

#     # Main loop
#     def run(self):
#         self.employee_id = input("Enter Employee ID (optional, press Enter to skip): ").strip() or None
#         print("\n▶ Tracking started.")
#         print("   - Countdown starts immediately when idle.")
#         print("   - Press any key to reset countdown.")
#         print("   - After countdown ends → webcam capture.")
#         print("   - Press 'q' to stop.\n")

#         listener = keyboard.Listener(on_press=self.on_key_press)
#         listener.start()

#         try:
#             while listener.is_alive():
#                 # If just went idle, start countdown immediately
#                 self.stop_countdown = False
#                 for remaining in range(COUNTDOWN_SECONDS, 0, -1):
#                     with self.lock:
#                         if self.stop_countdown:
#                             break
#                     print(f"\r⏳ Capturing in {remaining} seconds... ", end="", flush=True)
#                     time.sleep(1)

#                 with self.lock:
#                     if not self.stop_countdown:
#                         print("\n💤 Idle → capturing now...")
#                         self.capture_image()

#         except KeyboardInterrupt:
#             pass
#         finally:
#             listener.stop()
#             print("\n[EXIT] Tracker stopped.")

# if __name__ == "__main__":
#     EmployeeTracker().run()

