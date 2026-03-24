# agents.py

import random

class VirusAgent:
    """A base class for an agent infected with a virus."""
    def __init__(self, name, incubation_period_max, asymptomatic_proportion, comorbidity_proportion, infectious_period, viral_load_max_limit, infectious_radius, risk_factor):
        self.name = name
        self.incubation_period_max = incubation_period_max
        self.asymptomatic_proportion = asymptomatic_proportion
        self.comorbidity_proportion = comorbidity_proportion
        self.is_infected = False
        self.is_infectious = False
        self.is_dead = False
        self.is_asymptomatic = False
        self.days_infected = 0
        self.incubation_period = 0
        self.is_recovered = False
        self.infectious_period = infectious_period
        self.viral_load_max_limit = viral_load_max_limit
        self.infectious_radius = infectious_radius
        self.masked=False
        self.risk_factor = risk_factor

        # New variables
        self.age = max(0, min(100, int(random.gauss(40, 15))))  # Age in years, normal distribution with mean 40 and std 15
        self.has_comorbidities = random.random() < self.comorbidity_proportion  # Pre-existing conditions
        self.immune_strength = max(0.0, min(1.0, random.gauss(0.5, 0.15)))  # 0 (weak) to 1 (strong)
        self.viral_load = 0.0  # Initial viral load
        self.access_to_healthcare = random.choice([True, False])


    def infect(self):
        """Infect the agent and determine the incubation period."""
        self.is_infected = True
        self.is_dead = False
        self.is_asymptomatic = random.random() < self.asymptomatic_proportion
        self.incubation_period = random.randint(1, self.incubation_period_max)
        self.days_infected = 0
        self.is_infectious = False
        self.viral_load = random.uniform(0.1, 1.0)

    def update(self):
        """Update the agent's status each day, determining recovery or death."""
        if self.is_infected:
            self.days_infected += 1

            # agent becomes symptomatic when the infectious period ends. 
            if self.is_asymptomatic:
                if self.days_infected >= self.infectious_period:
                    self.is_asymptomatic = False


            # Become infectious after the incubation period ends
            if self.days_infected >= self.incubation_period:
                self.is_infectious = True

            # Increase viral load as infection progresses
            # More aggressive viral load increase for SARS-CoV-2
            # viral_load_increase = 0.5 if self.name == "SARS-CoV-2" else 0.1
            # self.viral_load += random.uniform(0.1, viral_load_increase)
    
            self.viral_load += random.uniform(0.1, 0.5)
        
                
            # Check health conditions to determine the outcome
            if self.recover_or_die(self.risk_factor) == 'die':
                self.die()
                return
            elif self.recover_or_die(self.risk_factor) == 'recover':
                self.recover()
                return
            
        

    def recover_or_die(self,risk_factor):
        """Determine if the agent recovers or dies based on various health factors."""
        # Ensure function doesn't execute on the first call by checking days_infected
        if self.days_infected <= self.incubation_period + self.infectious_period:
            return None
        
        # Probability of death increases with risk factor and viral load
        death_probability = self.risk_factor + (self.viral_load / self.viral_load_max_limit)
        
        # Higher age and comorbidities increase death probability
        if self.age > 75:
            death_probability += 0.2
        elif self.age > 60:
            death_probability += 0.1
        if self.has_comorbidities:
            death_probability += 0.3
        
        # Higher immune strength and access to healthcare decrease death probability
        death_probability -= self.immune_strength * 0.2
        if self.access_to_healthcare:
            death_probability -= 0.1
        
        # Ensure death_probability is between 0 and 1
        death_probability = min(max(death_probability, 0), 1)
        
        # Decide recovery or death based on calculated probabilities
        if random.random() < death_probability:
            return 'die'
        else:
            return 'recover'
        
        
                        


    def recover(self):
        """Recover the agent to a healthy state."""
        self.is_infected = False
        self.is_infectious = False
        self.days_infected = 0
        self.is_recovered = True

    def die(self):
        """Mark the agent as dead."""
        self.is_infected = False
        self.is_infectious = False
        self.is_dead = True


class InfluenzaAgent(VirusAgent):
    """An agent specifically infected with Influenza A."""
    def __init__(self, comorbidity_proportion):
        super().__init__(
            name="Influenza A",
            incubation_period_max=2,
            asymptomatic_proportion=0.05,
            comorbidity_proportion=comorbidity_proportion,
            infectious_period=4,
            viral_load_max_limit = 12,
            infectious_radius = 10,
            risk_factor = 0.1       # because of previously encountered mutations because of Antigenic Drift, Antigenic Shift
        )

class SARSCoV2Agent(VirusAgent):
    """An agent specifically infected with SARS-CoV-2."""
    def __init__(self, comorbidity_proportion):
        super().__init__(
            name="SARS-CoV-2",
            incubation_period_max=5,
            asymptomatic_proportion=0.4,
            comorbidity_proportion=comorbidity_proportion,
            infectious_period=14,
            viral_load_max_limit = 12,
            # infectious_radius = 30,
            infectious_radius = 30,
            risk_factor = 0.3       # because of never encountered mutations because of Antigenic Drift, Antigenic Shift
        )
