# Drone MDP Challenge: Autonomous Navigation via Value Iteration

## Overview
[cite_start]This project implements an intelligent autonomous drone agent designed to navigate and find optimal paths in a dynamic, stochastic grid world[cite: 882]. The environment is fraught with side winds, storm zones, and static obstacles, making deterministic pathfinding impossible. [cite_start]To solve this, the problem is formulated as a **Markov Decision Process (MDP)** [cite: 883][cite_start], and the agent utilizes the **Value Iteration** algorithm based on the Bellman Optimality Equation to extract the optimal policy[cite: 884, 897].

## Key Features & Heuristics
* [cite_start]**Stochastic Transition Model:** Handles wind disturbances where the drone has specific probabilities of moving forward or drifting to the sides[cite: 889].
* **Dynamic Cost & Damage System:** The step cost increases progressively based on the drone's accumulated damage level. [cite_start]The agent dynamically avoids high-risk areas as its damage approaches the terminal crash state[cite: 887, 946].
* [cite_start]**Medkit Farming Prevention:** Implemented a logical heuristic to prevent the agent from getting stuck in an infinite loop of collecting medkits when already at full health, effectively mitigating "computational overfitting"[cite: 902, 903, 904, 905].
* [cite_start]**Damage Cap Correction:** Developed an internal prediction layer to correctly identify terminal states (crashes) that the server's transition model failed to report, ensuring a strict zero-attrition rate[cite: 907, 908].

## Performance & Results
The agent achieved a **PERFECT** status across all evaluations:
* [cite_start]**Total Score:** 1443 (Significantly above the tournament threshold)[cite: 884, 922].
* [cite_start]**Success Rate:** 5/5 (100% target reach rate)[cite: 922].
* [cite_start]**Crash Rate:** 0 (Absolute safety)[cite: 922].
* [cite_start]**Efficiency:** Averaged 11 steps per episode, utilizing portals intelligently to bypass storms[cite: 922].

## Technical Documentation
For a comprehensive analysis including Value Heatmaps, Convergence Plots, and Optimal Policy Maps across different damage levels, please refer to the detailed Persian technical report:
[Project_Report.pdf](./projectai2.pdf)
