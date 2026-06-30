import json
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

def load_data(filename='mdp_data.json'):
    if not os.path.exists(filename):
        print(f"Error: {filename} not found! First run the simulation.")
        return None
    with open(filename, 'r') as f:
        return json.load(f)

def plot_convergence(deltas, theta):
    plt.figure(figsize=(10, 6))
    plt.plot(range(1, len(deltas) + 1), deltas, 'b-', linewidth=2, label='Max $\Delta V$')
    plt.axhline(y=theta, color='r', linestyle='--', linewidth=2, label=f'Threshold ($\\theta$ = {theta})')
    
    plt.yscale('log')
    plt.xlabel('Iteration Number', fontsize=12)
    plt.ylabel('Max $\Delta V$ (Log Scale)', fontsize=12)
    plt.title('Value Iteration Convergence', fontsize=14, fontweight='bold')
    plt.legend(fontsize=12)
    plt.grid(True, which="both", ls="--", alpha=0.6)
    
    plt.savefig('convergence.png', dpi=300, bbox_inches='tight')
    print("✓ Saved convergence.png")
    plt.close()

def plot_value_heatmap(data):
    rows, cols = data['rows'], data['cols']
    max_damage = 4
    
    fig, axes = plt.subplots(1, max_damage + 1, figsize=(25, 5))
    fig.suptitle('Value Heatmap for Different Damage Levels', fontsize=16, fontweight='bold', y=1.05)
    
    for d in range(max_damage + 1):
        ax = axes[d]
        V_matrix = np.full((rows, cols), np.nan)
        
        for r in range(rows):
            for c in range(cols):
                if [r, c] in data['obstacles']:
                    continue
                key = f"{r},{c},{d}"
                if key in data['V']:
                    V_matrix[r, c] = data['V'][key]
        
        im = ax.imshow(V_matrix, cmap='RdYlGn', interpolation='nearest')
        ax.set_title(f'Damage = {d}', fontsize=12)
        ax.set_xticks(range(cols))
        ax.set_yticks(range(rows))
        
        for gr, gc in data['goals']:
            ax.text(gc, gr, '🎯', ha='center', va='center', fontsize=16)
        for orw, ocl in data['obstacles']:
            rect = patches.Rectangle((ocl-0.5, orw-0.5), 1, 1, facecolor='#161b22', edgecolor='none')
            ax.add_patch(rect)

    cbar = fig.colorbar(im, ax=axes.ravel().tolist(), fraction=0.015, pad=0.04)
    cbar.set_label('State Value $V(s)$', fontsize=12)
    
    plt.savefig('value_heatmap.png', dpi=300, bbox_inches='tight')
    print("✓ Saved value_heatmap.png")
    plt.close()

def plot_policy_map(data):
    rows, cols = data['rows'], data['cols']
    max_damage = 4
    action_map = {'N': (0, -1), 'S': (0, 1), 'E': (1, 0), 'W': (-1, 0)}
    
    fig, axes = plt.subplots(1, max_damage + 1, figsize=(25, 5))
    fig.suptitle('Optimal Policy Map for Different Damage Levels', fontsize=16, fontweight='bold', y=1.05)
    
    for d in range(max_damage + 1):
        ax = axes[d]
        ax.set_xlim(-0.5, cols - 0.5)
        ax.set_ylim(rows - 0.5, -0.5)
        ax.set_xticks(range(cols))
        ax.set_yticks(range(rows))
        ax.set_title(f'Damage = {d}', fontsize=12)
        ax.grid(color='gray', linestyle='-', linewidth=0.5, alpha=0.3)
        
        for gr, gc in data['goals']:
            rect = patches.Rectangle((gc-0.5, gr-0.5), 1, 1, facecolor='#3fb950', alpha=0.4)
            ax.add_patch(rect)
            ax.text(gc, gr, '🎯', ha='center', va='center', fontsize=16)
            
        for orw, ocl in data['obstacles']:
            rect = patches.Rectangle((ocl-0.5, orw-0.5), 1, 1, facecolor='#161b22')
            ax.add_patch(rect)

        for r in range(rows):
            for c in range(cols):
                if [r, c] in data['obstacles'] or [r, c] in data['goals']: 
                    continue
                key = f"{r},{c},{d}"
                act = data['policy'].get(key)
                if act in action_map:
                    dx, dy = action_map[act]
                    ax.annotate('', xy=(c + dx*0.35, r + dy*0.35), xytext=(c, r),
                                arrowprops=dict(arrowstyle="->", color="#58a6ff", lw=2.0))

    plt.savefig('policy_map.png', dpi=300, bbox_inches='tight')
    print("✓ Saved policy_map.png")
    plt.close()

if __name__ == '__main__':
    data = load_data()
    if data:
        plot_convergence(data['deltas'], data['theta'])
        plot_value_heatmap(data)
        plot_policy_map(data)
        print("All plots generated successfully!")