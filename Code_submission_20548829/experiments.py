import csv
import numpy as np
import matplotlib.pyplot as plt
from simulation import simulate

# Configuration settings for the experiments
virus_types = ['influenza', 'sarscov2']
# num_agents_range = [200, 500, 1000, 2000]  # From  to  inclusive, in steps of 50
num_agents_range = [100,200,300]  # From  to  inclusive, in steps of 50
# comorbidity_proportions = np.arange(0.1, 0.6, 0.1)  # From 0.1 to 0.5 in steps of 0.1
comorbidity_proportions = np.arange(0.1, 0.41, 0.1)  # From 0.1 to 0.3 in steps of 0.1
iterations = 5  # Number of times each configuration is run
mitigation_strategies = ['mask', 'quarantine', 'both']

# CSV file to store results
results_filename = 'simulation_results.csv'
with open(results_filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Virus Type', 'Number of Agents', 'Comorbidity Proportion','mitigation_strategies' , 'Iteration', 'Days to End', 'Peak Day', 'Peak Infection','Total Infected' ,'Total Dead'])

    # Running the experiments
    for virus_type in virus_types:
        for num_agents in num_agents_range:
            for comorbidity_proportion in comorbidity_proportions:
                for mitigation_strategy in mitigation_strategies:
                    for iteration in range(iterations):
                        day, peak_infection_day, peak_infection, mitigation_strategies , total_infected, total_dead, total_recovered = simulate(virus_type, num_agents, comorbidity_proportion,mitigation_strategies, visualize=False,logging=True)
                        writer.writerow([virus_type, num_agents, comorbidity_proportion, mitigation_strategy ,iteration, day, peak_infection_day, peak_infection, total_infected, total_dead])


