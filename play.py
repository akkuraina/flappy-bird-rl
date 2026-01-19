import pygame
from stable_baselines3 import PPO
from flappy_env import FlappyBirdEnv

env = FlappyBirdEnv(render_mode="human")
model = PPO.load("flappy_ai")

obs, _ = env.reset()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    action, _ = model.predict(obs)

    obs, reward, done, _, _ = env.step(action)

    if done:
        obs, _ = env.reset()
