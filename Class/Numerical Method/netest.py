
import tkinter as tk
import threading
import urllib.request
import winsound

CHECK_INTERVAL = 1  # seconds

internet_connected = None
alert_active = False


def check_internet():
    """Check whether the internet is reachable."""
    try:
        urllib.request.urlopen(
            "https://www.google.com/generate_204",
            timeout=2
        )
        return True
    except Exception:
        return False


def play_alert():
    """Play the alert sound asynchronously."""
    winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)


def test_sound():
    """Play the same sound when the button is clicked."""
    play_alert()


def monitor_internet():
    global internet_connected, alert_active

    connected = check_internet()

    if connected:
        status_label.config(
            text="● Internet Connected",
            fg="green"
        )
        alert_active = False

    else:
        status_label.config(
            text="● Internet Disconnected!",
            fg="red"
        )

        # Play sound only when the connection first goes down.
        if not alert_active:
            play_alert()
            alert_active = True

    root.after(CHECK_INTERVAL * 1000, monitor_internet)


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Internet Connection Monitor")
root.geometry("360x220")
root.resizable(False, False)

title_label = tk.Label(
    root,
    text="Internet Monitor",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=(20, 10))

status_label = tk.Label(
    root,
    text="Checking connection...",
    font=("Arial", 12, "bold")
)
status_label.pack(pady=10)

test_button = tk.Button(
    root,
    text="Test Sound",
    font=("Arial", 11),
    command=test_sound,
    width=18
)
test_button.pack(pady=15)

info_label = tk.Label(
    root,
    text="Checking every second",
    font=("Arial", 9),
    fg="gray"
)
info_label.pack()

root.after(100, monitor_internet)
root.mainloop()
