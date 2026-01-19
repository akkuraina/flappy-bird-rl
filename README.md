# 🐦 Flappy Bird Reinforcement Learning AI

A Flappy Bird clone built from scratch in Python and trained using **Reinforcement Learning (PPO)**.  
The agent learns to play the game **by itself** using trial-and-error without any hardcoded rules.

> 🎯 Built using Gymnasium, Stable-Baselines3, and Pygame.

---

## 🚀 Features

- ✅ Custom Flappy Bird game environment
- ✅ Fully compatible Gymnasium RL environment
- ✅ Trained using PPO (Proximal Policy Optimization)
- ✅ Real-time visualization using Pygame
- ✅ Human can watch the AI play
- ✅ Physics-based movement & collision system
- ✅ Reward shaping for efficient learning

---

## 🧠 How It Works

The project uses **Reinforcement Learning**, where:

- The **Agent (AI bird)** observes the game state
- It chooses an **action**: Flap or Do Nothing
- The **Environment** updates the game
- The agent receives a **reward or penalty**
- Over time, the agent learns a **policy** to survive and pass pipes

---

## 🎮 Action Space

0 → Do nothing
1 → Flap

---

## 👁️ Observation Space

The agent observes the following 5 values:

1. Bird's vertical position
2. Bird's vertical velocity
3. Horizontal distance to next pipe
4. Vertical distance from pipe gap center
5. Pipe gap size
   (All values are normalized)

---

## 🏆 Reward Function

| Event                    | Reward |
| ------------------------ | ------ |
| Stay alive               | +0.05  |
| Pass a pipe              | +1.0   |
| Die (hit pipe or ground) | -1.0   |

This encourages:

- Long survival
- Successful pipe crossing

---

## 🧠 Algorithm Used

**PPO (Proximal Policy Optimization)**  
A stable and efficient policy-gradient, actor-critic reinforcement learning algorithm widely used in robotics and game AI.

---

## 📁 Project Structure

flappy_rl/
├── flappy_env.py # Custom Gymnasium environment
├── train.py # Training script
├── play.py # Watch the trained AI play
├── flappy_ai.zip # Trained model (after training)
└── README.md

---

## ⚙️ Installation

### 1️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/Scripts/activate   # Git Bash

2️⃣ Install Dependencies
pip install gymnasium stable-baselines3 pygame numpy torch

🏋️ Training the AI
python train.py


This will train the agent and save the model as:

flappy_ai.zip🕹️ Watching the AI Play
python play.py


A Pygame window will open showing the trained AI playing Flappy Bird.

🧪 Tech Stack

Python
Gymnasium
Stable-Baselines3 (PPO)
PyTorch
Pygame
NumPy

📚 Learning Outcomes

Custom Reinforcement Learning environment design
Reward shaping and state engineering
PPO training and evaluation
Game physics simulation
AI behavior analysis

🏆 Future Improvements

Increasing difficulty over time
Human playable mode
Score display
Multiple agents comparison (PPO vs DQN)
Better graphics & animations

👤 Author

Akanksha Raina
```
