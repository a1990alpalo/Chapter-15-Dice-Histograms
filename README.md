# Chapter 15: Dice Histogram Comparison

## Question Selected

**Create different histogram charts for rolling two six-sided dice or two eight-sided dice. Use the example from the textbook resources, `dice_visual.py`. Discuss the differences and similarities of the distribution of the results. In general, how does this correlate with the distribution of two n-sided dice? Search for relevant discussions on the internet.**

## Response

For this assignment, I used Python and Plotly Express to simulate rolling two six-sided dice (2D6) and two eight-sided dice (2D8) 10,000 times each. The program adds the values of both dice after every roll, counts how frequently each sum occurs, and displays the results in two interactive histogram-style bar charts.

Both charts have a similar triangular and approximately symmetrical distribution. The sums near the center occur more frequently because there are more combinations capable of producing them. With two D6 dice, the possible sums range from 2 through 12. Seven is the most frequent result because it can be produced in six ways, including 1 + 6, 2 + 5, and 3 + 4 in either order. In contrast, 2 and 12 can each be produced in only one way. The Wolfram MathWorld discussion of dice confirms that the probability of rolling a 7 with two D6 dice is 6/36, while the probability of either extreme is only 1/36.

The 2D8 chart follows the same pattern but has a wider range from 2 through 16. Its most frequent sum is 9, which can be produced in eight ways. In general, two identical n-sided dice produce sums from 2 through 2n, with n + 1 as the most probable result. Increasing the number of simulated rolls makes the experimental distribution appear smoother and closer to the theoretical probability distribution.

## Project Files

* `die.py` defines the reusable `Die` class.
* `dice_visual.py` performs both simulations and creates the charts.
* `two_d6_histogram.html` contains the interactive 2D6 chart.
* `two_d8_histogram.html` contains the interactive 2D8 chart.

## Running the Program

Install the required packages:

```bash
python -m pip install plotly pandas
```

Run the simulation:

```bash
python dice_visual.py
```

Running the program generates both interactive HTML charts in the project directory.

## Sources

* Matthes, Eric. *Python Crash Course: A Hands-On, Project-Based Introduction to Programming*. 3rd ed., No Starch Press, 2023, Chapter 15, “Generating Data.”
* Weisstein, Eric W. [“Dice.” Wolfram MathWorld](https://mathworld.wolfram.com/Dice.html).
* Plotly. [“Bar Charts in Python.” Plotly Python Documentation](https://plotly.com/python/bar-charts/).
