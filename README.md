# 🐢 Turtle Crossing Game

This project is a Python implementation of a Frogger-style crossing game using the `turtle` graphics library.  
The player controls a turtle that must cross the road while avoiding cars. Each successful crossing increases the level and speeds up the cars.

---

## 📂 Project Structure
turtle_crossing/

├── main.py          (Game loop and screen setup)

├── player.py        (Player class (turtle movement))

├── car_manager.py   (Car creation and movement logic)

├── scoreboard.py    (Scoreboard and level tracking)

---

## ⚙️ How It Works
1. **Player Movement** → The player moves upward using the arrow key.  
2. **Car Generation** → Cars are created randomly and move across the screen.  
3. **Collision Detection** → If the player collides with a car, the game ends.  
4. **Level Progression** → Each time the player reaches the finish line, the level increases and cars move faster.  
5. **Game Over** → Displayed when the player hits a car.  

---

## 📑 Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/turtle_crossing.git
cd turtle_crossing
2. Run the Game
bash
python main.py

🚀 Gameplay Controls
Up Arrow → Move the turtle upward

The goal is to reach the top of the screen without colliding with cars.

🎉 Example Output

When the player reaches the finish line:
Level Up! Cars move faster.

When the player collides with a car:
Game Over
