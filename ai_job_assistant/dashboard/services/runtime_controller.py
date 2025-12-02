import time

session_running = True

def start_timer(session_id):
    global session_running
    session_running = True
    start_time = time.time()
    while time.time() - start_time < 3600 and session_running:
        time.sleep(1)

def end_timer(session_id):
    global session_running
    session_running = False
    print(f"Session {session_id} ended.")

def pause():
    global session_running
    session_running = False
