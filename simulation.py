import random
import numpy as np
from agents import InfluenzaAgent, SARSCoV2Agent
import matplotlib.pyplot as plt
import time
import csv

class MovingAgent:
    """Wrapper class that adds movement and position tracking to a virus agent."""
    def __init__(self, agent, boundary_size):
        """Initialize a moving agent with random velocity and position within a confined space."""
        self.agent = agent
        self.position = np.array([random.uniform(0, boundary_size), random.uniform(0, boundary_size)])
        self.velocity = np.array([random.uniform(-1, 1), random.uniform(-1, 1)])
        # self.velocity = np.array([random.uniform(-2.5, 2.5), random.uniform(-2.5, 2.5)])
        self.boundary_size = boundary_size
        self.status = "susceptible"

    def move(self):
        if self.status != "dead":
            self.position += self.velocity
            for i in range(2):
                if self.position[i] <= 0 or self.position[i] >= self.boundary_size:
                    self.velocity[i] = -self.velocity[i]

    def update_status(self):
        self.agent.update()
        if self.agent.is_infected:
            if self.agent.is_infectious:
                self.status = "infectious"
            else:
                self.status = "incubating"
        elif self.agent.is_dead:
            self.status = "dead"
        elif self.agent.is_recovered:
            self.status = "recovered"
        else:
            self.status = "susceptible"

def reduce_velocities(agents_to_mitigate):
    # Reduce the velocity of the selected agents by 5%
    for agent in agents_to_mitigate:
        # print(f'velocities before {agent.velocity}')
        # agent.velocity *= 0.0
        agent.velocity *= 0.05
        # print(f'velocities after {agent.velocity}')

def mask(agents_to_mitigate):
    for agent in agents_to_mitigate:
        if not agent.agent.masked:
            # print(f'radius before {agent.agent.infectious_radius}')
            agent.agent.infectious_radius = int(agent.agent.infectious_radius / 4.0)
            # print(f'radius after {agent.agent.infectious_radius}')
            agent.agent.masked = True


def simulate(virus_type, num_agents, comorbidity_proportion=0.2, mitigation_strategies='mask' , mitigation_population=0.8, visualize=False, logging=False):
    AgentClass = InfluenzaAgent if virus_type == "influenza" else SARSCoV2Agent
    boundary_size = 1000
    agents = [MovingAgent(AgentClass(comorbidity_proportion=comorbidity_proportion), boundary_size) for _ in range(num_agents)]

    day = 0
    peak_infection_day = 0
    total_infected = 0
    peak_infection = 0

    # Open a CSV file to log the results
    with open('daily_logs.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        # Write the header
        writer.writerow(['Day', 'Daily Infected', 'Total Infected', 'Total Dead', 'Total Recovered'])

        if day == 0:
            for agent in agents:
                if random.random() < 0.05:
                    agent.agent.infect()

        if visualize:
            plt.ion()
            fig, ax = plt.subplots()
            ax.set_xlim([0, 1000])
            ax.set_ylim([0, 1000])
            scatter = ax.scatter([], [], c=[])

            def update_plot(agents):
                colors = {'susceptible': 'green', 'incubating': 'yellow', 'infectious': 'red', 'recovered': 'blue', 'dead': 'black'}
                x = [agent.position[0] for agent in agents]
                y = [agent.position[1] for agent in agents]
                c = [colors[agent.status] for agent in agents]
                scatter.set_offsets(np.column_stack([x, y]))
                scatter.set_color(c)
                plt.draw()
                plt.pause(0.01)

        total_infected = sum(1 for agent in agents if agent.agent.is_infected)

        while True:
            # time.sleep(0.5)
        # for i in range(1001):
            if visualize:
                update_plot(agents)
            day += 1
            infected_count_day = 0
            for agent in agents:
                if not agent.agent.is_dead:
                    agent.move()
                    agent.update_status()

            # Apply mitigation strategies if at least 10% of agents are infectious
            infectious_count = sum(1 for agent in agents if agent.status == "infectious")
            total_agents = len(agents)
            infectious_percentage = (infectious_count / total_agents) * 100
            if infectious_percentage >= 10:

                num_agents_to_mitigate = int(len(agents) * mitigation_population)
                # Randomly select agents to mitigate
                agents_to_mitigate = random.sample(agents, num_agents_to_mitigate)

                if mitigation_strategies == 'quarantine':
                    reduce_velocities(agents_to_mitigate)
                if mitigation_strategies == 'mask':
                    mask(agents_to_mitigate)
                if mitigation_strategies == 'both':
                    reduce_velocities(agents_to_mitigate)
                    mask(agents_to_mitigate)

            for i, agent in enumerate(agents):
                if agent.agent.is_infectious:
                    for j, other in enumerate(agents):
                        if i != j and np.linalg.norm(agent.position - other.position) <= agent.agent.infectious_radius and not other.agent.is_infected and not other.agent.is_dead:
                            other.agent.infect()
                            infected_count_day += 1

            if infected_count_day > peak_infection:
                peak_infection = infected_count_day
                peak_infection_day = day

            total_infected += infected_count_day
            total_recovered = sum(1 for agent in agents if agent.agent.is_recovered)
            total_dead = sum(1 for agent in agents if agent.agent.is_dead)
            
            if not logging:
                # Write the daily data to the CSV file
                writer.writerow([day, infected_count_day, total_infected, total_dead, total_recovered])

            print(f"Day {day}: Daily Infected: {infected_count_day}, Total Infected: {total_infected}, Total Dead: {total_dead}, Total Recovered: {total_recovered}")
            if not any(agent.agent.is_infected for agent in agents):
                break
                # pass

        if visualize:
            plt.ioff()
            plt.show()

    return day, peak_infection_day, peak_infection, mitigation_strategies , total_infected, total_dead, total_recovered



if __name__ == "__main__":
    virus_type = "sarscov2"          # Choose "influenza" or "sarscov2"
    num_agents = 5000                 # number of agents 
    visualize = False                # Set to False to simulate without visualization
    comorbidity_proportion = 0.10    # proportion of agents who have some preexisting medical conditions
    logging = True                   # set true if you want to log daily data
    mitigation_population = 0.75      # proportion of population that follows the mitigation strategy
    mitigation_strategies = 'mask'   # set to quarantine, mask, both
    results = simulate(virus_type, num_agents, comorbidity_proportion, mitigation_strategies , mitigation_population, visualize,logging)
    print(f"Time it took for infection to die out: {results[0]}, Time to peak infection: {results[1]} days, \
          Peak infection count: {results[2]}, mitigation strategy used: {results[3]}, total infected: {results[4]}, \
          Total dead: {results[5]}, Total recovered: {results[6]}")