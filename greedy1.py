##hubitable question
## TASKS AND DEADLINES

def max_reward(tasks):
    #sort by duration
    tasks.sort(key=lambda x: x[0])
    time = 0
    reward = 0
    
    for duration, deadline in tasks:
        time += duration
        reward += (deadline-time)
    return reward
    
n = 3 ##number of tasks
tasks = [(6,10), (8,15), (5,12)]
print(max_reward(tasks))