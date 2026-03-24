import pandas as pd
import matplotlib.pyplot as plt
import os

# Load the data
data = pd.read_csv('simulation_results_corrected_copy.csv')

# Save plot function
def save_plot(plt, filename, title):
    plt.title(title)
    # Create 'plots' directory if it doesn't exist
    if not os.path.exists('plots'):
        os.makedirs('plots')
    # Construct the full file path
    full_path = os.path.join('plots', filename)
    plt.savefig(full_path, format='png', dpi=300)  # Save as high resolution PNG file
    plt.show()

# plot 1: Average total infected by mitigation strategy
right_pivot = data.pivot_table(index='mitigation_strategies', values='Total Infected', aggfunc='mean')
right_pivot.plot(kind='bar', figsize=(10, 7))
plt.ylabel('Average Total Infected')
plt.xlabel('Mitigation Strategies')
plt.title('Average Total Infected by Mitigation Strategies')
save_plot(plt, 'average_total_infected.png', 'Average Total Infected by Mitigation Strategies')



# plot 2: Peak Infection Trends by mitigation strategy
pivot_peak = data.pivot_table(index='Number of Agents', columns=['Virus Type', 'mitigation_strategies'], values='Peak Infection', aggfunc='mean')
pivot_peak.plot(kind='line', marker='o')
plt.ylabel('Average Peak Infection')
plt.xlabel('Number of Agents')
save_plot(plt, 'peak_infection_trends.png', 'Average Peak Infection by Number of Agents and Mitigation Strategy')


# plot 3: Duration of Outbreak by mitigation strategy
pivot_days = data.pivot_table(index='Number of Agents', columns=['Virus Type', 'mitigation_strategies'], values='Days to End', aggfunc='mean')
pivot_days.plot(kind='line')
plt.ylabel('Average Days to End')
save_plot(plt, 'duration_of_outbreak.png', 'Average Duration of Outbreak by Number of Agents, Comorbidity, and Mitigation Strategy')


# plot 4: Mortality Rates by comorbidity proportion and mitigation strategy
data['Mortality Rate'] = data['Total Dead'] / data['Number of Agents']

# Create figure and subplots
fig, axs = plt.subplots(1, 2, figsize=(14, 7))

# Plot on the left: Mortality Rate by Comorbidity Proportion
pivot_mortality_comorbidity = data.pivot_table(index='Comorbidity Proportion', values='Mortality Rate', aggfunc='mean')
pivot_mortality_comorbidity.plot(kind='bar', ax=axs[0], legend=False)
axs[0].set_ylabel('Mortality Rate')
axs[0].set_xlabel('Comorbidity Proportion')
axs[0].set_title('Mortality Rate by Comorbidity Proportion')

# Plot on the right: Mortality Rate by Mitigation Strategy
pivot_mortality_strategy = data.pivot_table(index='mitigation_strategies', values='Mortality Rate', aggfunc='mean')
pivot_mortality_strategy.plot(kind='bar', ax=axs[1], legend=False)
axs[1].set_ylabel('Mortality Rate')
axs[1].set_xlabel('Mitigation Strategies')
axs[1].set_title('Mortality Rate by Mitigation Strategies')

# Set the same y-axis scale for both subplots
y_min = min(pivot_mortality_comorbidity['Mortality Rate'].min(), pivot_mortality_strategy['Mortality Rate'].min())
y_max = max(pivot_mortality_comorbidity['Mortality Rate'].max(), pivot_mortality_strategy['Mortality Rate'].max())
axs[0].set_ylim(y_min, y_max)
axs[1].set_ylim(y_min, y_max)

# Save the plot
save_plot(plt, 'mortality_rates_subplot.png', 'Mortality Rate by Comorbidity Proportion and Mitigation Strategy')
