import json

def compute_policy(api):
    # دریافت دقیق پارامترها از محیط (الزام بخش ۸ داک)
    params = api.get_env_params()
    gamma = params['gamma'] 
    rows = params['rows']
    cols = params['cols']

    THETA = 1e-5
    MAX_ITER = 2000

    states = api.get_all_states()
    V = {s: 0.0 for s in states}
    policy = {}
    deltas_history = [] 
    
    for iteration in range(MAX_ITER):
        delta = 0.0
        for s in states:
            if api.is_terminal(s):
                V[s] = 0.0
                continue

            actions = api.get_possible_actions(s)
            if not actions: continue
                
            best_val = float('-inf')
            for a in actions:
                q = 0.0
                for ns, prob in api.get_transitions(s, a):
                    nr, nc, _ = ns
                    current_dmg = s[2]
                    dest_type = api.get_cell_type(ns)
                    
                    # محاسبه آسیب واقعی جهت تشخیص دقیق لحظه سقوط (تطابق با قوانین شبیه‌ساز)
                    true_next_dmg = current_dmg
                    if dest_type == 'storm':
                        sev = api.get_storm_severity(ns)
                        inc = {1:1, 2:1, 3:2}.get(sev, 1)
                        true_next_dmg = current_dmg + inc
                    elif dest_type == 'medkit':
                        true_next_dmg = max(current_dmg - 1, 0)
                    
                    if true_next_dmg >= 5:
                        # اعمال دقیق جریمه سقوط بر اساس قوانین بخش ۵.۲ داک
                        q += prob * (-200.0)
                    else:
                        true_ns = (nr, nc, true_next_dmg)
                        reward = api.get_reward(s, a, true_ns)
                        
                        # خنثی‌سازی توهم دریافت امتیاز بی‌نهایت از مدکیت در حالت سلامت کامل
                        if dest_type == 'medkit' and current_dmg == 0:
                            reward -= 25.0
                            
                        q += prob * (reward + gamma * V.get(true_ns, 0.0))
                    
                if q > best_val:
                    best_val = q

            delta = max(delta, abs(best_val - V[s]))
            V[s] = best_val

        deltas_history.append(delta)
        if delta < THETA:
            print(f"[policy.py] Value Iteration converged in {iteration + 1} iterations.")
            break

    # استخراج سیاست نهایی (Policy Extraction)
    for s in states:
        if api.is_terminal(s): continue
        actions = api.get_possible_actions(s)
        if not actions: continue
            
        best_action, best_q = None, float('-inf')
        for a in actions:
            q = 0.0
            for ns, prob in api.get_transitions(s, a):
                nr, nc, _ = ns
                current_dmg = s[2]
                dest_type = api.get_cell_type(ns)
                
                true_next_dmg = current_dmg
                if dest_type == 'storm':
                    sev = api.get_storm_severity(ns)
                    inc = {1:1, 2:1, 3:2}.get(sev, 1)
                    true_next_dmg = current_dmg + inc
                elif dest_type == 'medkit':
                    true_next_dmg = max(current_dmg - 1, 0)
                
                if true_next_dmg >= 5:
                    q += prob * (-200.0)
                else:
                    true_ns = (nr, nc, true_next_dmg)
                    reward = api.get_reward(s, a, true_ns)
                    
                    if dest_type == 'medkit' and current_dmg == 0:
                        reward -= 25.0
                        
                    q += prob * (reward + gamma * V.get(true_ns, 0.0))
                
            if q > best_q:
                best_q, best_action = q, a

        if best_action:
            policy[s] = best_action

    # ذخیره داده‌ها برای فایل visualize.py جهت رسم نمودارهای اجباری
    obstacles, goals = [], []
    for row_idx in range(rows):
        for col_idx in range(cols):
            t = api.get_cell_type((row_idx, col_idx, 0))
            if t == 'obstacle': obstacles.append([row_idx, col_idx])
            elif t == 'goal': goals.append([row_idx, col_idx])

    with open('mdp_data.json', 'w') as f:
        json.dump({
            'rows': rows, 'cols': cols, 'theta': THETA,
            'deltas': deltas_history, 'obstacles': obstacles, 'goals': goals,
            'V': {f"{k[0]},{k[1]},{k[2]}": v for k, v in V.items()},
            'policy': {f"{k[0]},{k[1]},{k[2]}": v for k, v in policy.items()}
        }, f)
        
    return policy