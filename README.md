# 🧙 League Role Recommender

A Python + Tkinter desktop app that recommends League of Legends champions based on your chosen lane role (Top, Jungle, Mid, ADC, or Support).

It uses Riot's **Data Dragon API** to fetch live champion data, and displays the best 3 champions per role with icons, fade-in animations, and sound effects — all wrapped in a clean League-inspired UI.

---

## 🎮 Features
- 🧠 Role-based champion recommendations  
- 🌀 Animated loading spinner and fade-in effects  
- 🔊 Sound feedback with each reveal  
- 🎨 Dynamic background from Riot’s Data Dragon  
- 💻 Works 100% locally (only requires internet for champion data)

---

## ⚙️ Requirements
- Python **3.10+**
- Internet connection (for live data)
- The following Python packages:
  ```bash
  pip install requests Pillow pygame


## 💻 How to RUN
- Clone the repo
  ```bash
  git clone https://github.com/ickotron/league_role_recommender.git
  cd league_role_recommender

- Install dependencies
  ```bash
  pip install -r requirements.txt

- Run the app
python main.py

