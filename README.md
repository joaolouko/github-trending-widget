# GitHub Trending Widget

A lightweight desktop widget built with Python and Tkinter that displays the top trending GitHub repositories in real-time. The app fetches data from the GitHub Search API and presents it in a compact, always-on-top floating window with a modern dark UI.

---

## 🚀 Features

- 📊 Displays top 3 trending GitHub repositories
- 🔄 Auto-refresh every 30 seconds
- 🧠 Uses GitHub Search API (recent repositories sorted by stars)
- 🪟 Always-on-top floating widget mode
- 📉 Compact / expanded view toggle
- 🖱️ Draggable window (custom drag handle)
- 🔗 Clickable repository links
- ⭐ Star count display
- 🎨 Minimal dark-themed UI

---

## 🖥️ Preview

- Expanded mode: shows full cards with repository details
- Compact mode: single-line layout for minimal screen usage
- Floating widget positioned anywhere on your screen

---

## 📦 Requirements

Make sure you have Python 3 installed.

Install dependencies:

```bash
pip install requests
````

---

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/your-username/github-trending-widget.git
cd github-trending-widget
```

Run the app:

```bash
python main.py
```

---

## 🧠 How It Works

The app uses the GitHub Search API:

```
https://api.github.com/search/repositories
```

It queries repositories created in the last 7 days and sorts them by star count:

```python
q=created:>YYYY-MM-DD
sort=stars
order=desc
per_page=3
```

The results are refreshed automatically every 30 seconds.

---

## 🧩 UI Modes

### 📌 Expanded Mode

* Shows repository name
* Star count ⭐
* Clickable link 🔗
* Card-based layout

### 📉 Compact Mode

* Single-line layout
* Optimized for minimal screen space
* Smaller font size

---

## 🖱️ Controls

* ⋮ Menu:

  * Toggle Mode (expand / compact)
  * Close application

* ⠿ Drag handle:

  * Move the widget anywhere on the screen

* — Button:

  * Quick toggle between modes

---

## ⚙️ Configuration

You can modify key settings inside the code:

```python
INTERVAL = 30000  # Refresh interval (ms)
per_page = 3      # Number of repositories shown
days_back = 7     # Trending time window
```

---

## 📌 Possible Improvements

* Add language filters (Python, JavaScript, etc.)
* Save window position between sessions
* Add notifications when ranking changes
* Add GitHub authentication (higher rate limits)
* Add smooth animations for UI transitions
* Add system tray support

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Built with Python + Tkinter for learning and experimentation with UI design and GitHub API integration.

