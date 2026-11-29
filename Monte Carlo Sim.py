import numpy as np
import matplotlib.pyplot as plt


years = 30
simulations = 10000

Mreturn = input("What is average return expected?")
mean_return = float(Mreturn)/100
Avolatility = input("What is average volatility expected?")
volatility = float(Avolatility)/100

results = np.zeros((years + 1, simulations))

starting_capital = 10000
results[0] = starting_capital
for year in range(1, years + 1):
    yearly_returns = np.random.normal(
        int(mean_return),
        int(volatility),
        simulations
    )
    results[year] = (
        results[year - 1]
        * (1 + yearly_returns)
    )


final_capital = results[-1]
print("Average", final_capital.mean())

loss_probability = np.mean(final_capital < starting_capital)

print("Chance of losing money", loss_probability * 100, "%")

plt.plot(results)
plt.xlabel("Years")
plt.ylabel("Portfolio Value")
plt.title("30-Year Monte Carlo Simulation")
plt.show()