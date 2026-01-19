import gymnasium as gym
from gymnasium import spaces
import numpy as np
import random
import pygame

class FlappyBirdEnv(gym.Env):
    metadata = {"render_modes": ["human"]}

    def __init__(self, render_mode=None):
        super(FlappyBirdEnv, self).__init__()

        # Screen
        self.WIDTH = 400
        self.HEIGHT = 600

        # Bird
        self.bird_x = 80
        self.bird_y = self.HEIGHT // 2
        self.bird_vel = 0

        self.gravity = 0.6
        self.jump_strength = -10

        # Pipes
        self.pipe_width = 60
        self.pipe_gap = 160
        self.pipe_speed = 4

        self.pipes = []

        # RL Spaces
        self.action_space = spaces.Discrete(2)  # 0 = do nothing, 1 = flap

        self.observation_space = spaces.Box(
            low=-1.0,
            high=1.0,
            shape=(5,),
            dtype=np.float32
        )

        self.render_mode = render_mode

        if self.render_mode == "human":
            pygame.init()
            self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
            pygame.display.set_caption("Flappy Bird RL")
            self.clock = pygame.time.Clock()

    # ---------------------------------------
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        self.bird_y = self.HEIGHT // 2
        self.bird_vel = 0

        self.pipes = []
        self._spawn_pipe()

        self.score = 0
        self.done = False

        return self._get_obs(), {}

    # ---------------------------------------
    def _spawn_pipe(self):
        gap_y = random.randint(150, self.HEIGHT - 150)
        self.pipes.append({
            "x": self.WIDTH,
            "gap_y": gap_y,
            "passed": False
        })

    # ---------------------------------------
    def step(self, action):

        reward = 0.05  # survival reward

        # 1. Handle action
        if action == 1:
            self.bird_vel = self.jump_strength

        # 2. Physics
        self.bird_vel += self.gravity
        self.bird_y += self.bird_vel

        # 3. Move pipes
        for pipe in self.pipes:
            pipe["x"] -= self.pipe_speed

        # 4. Spawn new pipe
        if self.pipes[-1]["x"] < self.WIDTH - 200:
            self._spawn_pipe()

        # 5. Remove old pipes
        if self.pipes[0]["x"] < -self.pipe_width:
            self.pipes.pop(0)

        # 6. Collision detection
        bird_rect = pygame.Rect(self.bird_x, self.bird_y, 30, 30)

        terminated = False

        for pipe in self.pipes:
            top_rect = pygame.Rect(pipe["x"], 0, self.pipe_width, pipe["gap_y"] - self.pipe_gap//2)
            bottom_rect = pygame.Rect(pipe["x"], pipe["gap_y"] + self.pipe_gap//2, self.pipe_width, self.HEIGHT)

            if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                reward = -1.0
                terminated = True

            # Passed pipe
            if not pipe["passed"] and pipe["x"] + self.pipe_width < self.bird_x:
                pipe["passed"] = True
                reward = 1.0
                self.score += 1

        # 7. Floor / ceiling collision
        if self.bird_y < 0 or self.bird_y > self.HEIGHT:
            reward = -1.0
            terminated = True

        if self.render_mode == "human":
            self.render()

        return self._get_obs(), reward, terminated, False, {}

    # ---------------------------------------
    def _get_obs(self):
        # Find next pipe
        next_pipe = None
        for pipe in self.pipes:
            if pipe["x"] + self.pipe_width > self.bird_x:
                next_pipe = pipe
                break

        dx = (next_pipe["x"] - self.bird_x) / self.WIDTH
        dy = (next_pipe["gap_y"] - self.bird_y) / self.HEIGHT

        return np.array([
            self.bird_y / self.HEIGHT,
            self.bird_vel / 10,
            dx,
            dy,
            self.pipe_gap / self.HEIGHT
        ], dtype=np.float32)

    # ---------------------------------------
    def render(self):
        self.screen.fill((135, 206, 235))

        # Bird
        pygame.draw.rect(self.screen, (255, 255, 0), (self.bird_x, self.bird_y, 30, 30))

        # Pipes
        for pipe in self.pipes:
            pygame.draw.rect(self.screen, (0, 200, 0), (pipe["x"], 0, self.pipe_width, pipe["gap_y"] - self.pipe_gap//2))
            pygame.draw.rect(self.screen, (0, 200, 0), (pipe["x"], pipe["gap_y"] + self.pipe_gap//2, self.pipe_width, self.HEIGHT))

        pygame.display.flip()
        self.clock.tick(60)
