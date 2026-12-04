import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import random as rd

years = 25
simulations = int(1000)
start_cap = 10000
mean_return = float(0.1936)
volatility =  float(0.15)


results = np.zeros((years + 1, simulations))
results[0] = start_cap
event = rd.randint(1, 100 )

for year in range(1, years + 1):
    if event <= 2 : 
        event_act = float(-0.075)
    elif event <= 4 :
        event_act = float(0.075)
    else:
        event_act = float(0)

    yearly_returns = np.random.normal(
        mean_return,
        volatility,
        simulations
    )
    results[year] = (results[year-1] + (results[year-1] * yearly_returns) + (event_act * results[year-1])
    )

final_cap = results[-1]
lowest = final_cap.min()
highest = final_cap.max()
average = final_cap.mean()

print("Average", final_cap.mean())
print("Highest", float(highest))
print("Lowest", float(lowest))

plt.plot(results)
plt.gca().yaxis.set_major_formatter(
    mtick.FuncFormatter(lambda x, _: f'${x:.1f}')
)
plt.xlabel("Years")
plt.ylabel("Total Value")
plt.title("Monte Carlo Simulation")
plt.axhline(highest, linestyle="--", label=f"Highest: ${highest:,.0f}")
plt.axhline(lowest, color='blue', linestyle="--", label=f"Lowest: ${lowest:,.0f}")
plt.axhline(average, linestyle="--", label=f"Average: ${average:,.0f}")
plt.legend()
plt.show()