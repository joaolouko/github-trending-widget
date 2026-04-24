import tkinter as tk
from tkinter import Menu
import requests
from datetime import datetime, timedelta
import webbrowser

INTERVAL = 30000
is_minimized = False
repos_cache = []

def fetch_trending():
    global repos_cache

    status.config(text="Updating...")

    days_back = 7
    date = (datetime.now() - timedelta(days=days_back)).strftime('%Y-%m-%d')

    url = "https://api.github.com/search/repositories"
    params = {
        "q": f"created:>{date}",
        "sort": "stars",
        "order": "desc",
        "per_page": 3
    }

    try:
        response = requests.get(url, params=params)

        if response.status_code != 200:
            status.config(text=f"API Error: {response.status_code}")
            return

        data = response.json()
        repos_cache = data.get("items", [])

        render()

        status.config(text=f"Updated: {datetime.now().strftime('%H:%M:%S')}")

    except Exception as e:
        status.config(text=f"Error: {e}")

    window.after(INTERVAL, fetch_trending)


def render():
    for w in content_frame.winfo_children():
        w.destroy()

    if is_minimized:
        for repo in repos_cache:
            create_compact_row(repo)
    else:
        for repo in repos_cache:
            create_card(repo)

    resize_window()


def create_card(repo):
    card = tk.Frame(content_frame, bg="#1e1e1e", bd=1, relief="solid")
    card.pack(fill="x", pady=5, padx=10)

    top = tk.Frame(card, bg="#1e1e1e")
    top.pack(fill="x", padx=10, pady=(5, 0))

    tk.Label(
        top,
        text=repo["name"],
        fg="white",
        bg="#1e1e1e",
        font=("Segoe UI", 10, "bold")
    ).pack(side="left")

    link = tk.Label(
        top,
        text="🔗",
        fg="#4ea1ff",
        bg="#1e1e1e",
        cursor="hand2"
    )
    link.pack(side="right")
    link.bind("<Button-1>", lambda e: webbrowser.open(repo["html_url"]))

    tk.Label(
        card,
        text=f"⭐ {repo['stargazers_count']}",
        fg="#ffd700",
        bg="#1e1e1e",
        font=("Segoe UI", 9)
    ).pack(anchor="w", padx=10, pady=(0, 5))


def create_compact_row(repo):
    row = tk.Frame(content_frame, bg="#1e1e1e")
    row.pack(fill="x", padx=10, pady=2)

    tk.Label(
        row,
        text=repo["name"],
        fg="white",
        bg="#1e1e1e",
        font=("Segoe UI", 8, "bold")
    ).pack(side="left", padx=5)

    tk.Label(
        row,
        text=f"⭐ {repo['stargazers_count']}",
        fg="#ffd700",
        bg="#1e1e1e",
        font=("Segoe UI", 8)
    ).pack(side="left", padx=5)

    link = tk.Label(
        row,
        text="🔗",
        fg="#4ea1ff",
        bg="#1e1e1e",
        cursor="hand2",
        font=("Segoe UI", 8)
    )
    link.pack(side="right", padx=5)
    link.bind("<Button-1>", lambda e: webbrowser.open(repo["html_url"]))


def toggle_mode():
    global is_minimized
    is_minimized = not is_minimized
    render()


def close_app():
    window.destroy()


def show_menu(event):
    menu.post(event.x_root, event.y_root)


def start_drag(event):
    window._drag_x = event.x
    window._drag_y = event.y


def drag(event):
    x = event.x_root - window._drag_x
    y = event.y_root - window._drag_y
    window.geometry(f"+{x}+{y}")


def resize_window():
    window.update_idletasks()

    width = 350
    height = content_frame.winfo_reqheight() + 60

    height = max(height, 100 if is_minimized else 180)

    x = window.winfo_x()
    y = window.winfo_y()

    window.geometry(f"{width}x{height}+{x}+{y}")


window = tk.Tk()
window.configure(bg="#121212")
window.overrideredirect(True)
window.attributes("-topmost", True)
window.resizable(False, False)

menu = Menu(window, tearoff=0)
menu.add_command(label="Toggle Mode", command=toggle_mode)
menu.add_command(label="Close", command=close_app)

topbar = tk.Frame(window, bg="#121212")
topbar.pack(fill="x")

menu_btn = tk.Label(topbar, text="⋮", fg="white", bg="#121212", font=("Segoe UI", 12), cursor="hand2")
menu_btn.pack(side="left", padx=5)
menu_btn.bind("<Button-1>", show_menu)

drag_btn = tk.Label(topbar, text="⠿", fg="white", bg="#121212", cursor="fleur")
drag_btn.pack(side="left", padx=5)
drag_btn.bind("<Button-1>", start_drag)
drag_btn.bind("<B1-Motion>", drag)

tk.Frame(topbar, bg="#121212").pack(side="left", expand=True)

min_btn = tk.Label(topbar, text="—", fg="white", bg="#121212", cursor="hand2")
min_btn.pack(side="right", padx=5)
min_btn.bind("<Button-1>", lambda e: toggle_mode())

status = tk.Label(window, text="Loading...", fg="#aaaaaa", bg="#121212", font=("Segoe UI", 8))
status.pack()

content_frame = tk.Frame(window, bg="#121212")
content_frame.pack(fill="both", expand=True)

window.after(100, fetch_trending)

window.mainloop()