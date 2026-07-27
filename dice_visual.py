import plotly.express as px

from die import Die


def create_dice_chart(num_sides, number_of_rolls, output_file):
    """Simulate two identical dice and save the results as a histogram."""

    die_1 = Die(num_sides)
    die_2 = Die(num_sides)

    # Roll both dice and store their sums.
    results = []
    for roll_number in range(number_of_rolls):
        result = die_1.roll() + die_2.roll()
        results.append(result)

    # Count the frequency of every possible result.
    minimum_result = 2
    maximum_result = die_1.num_sides + die_2.num_sides
    possible_results = range(minimum_result, maximum_result + 1)

    frequencies = []
    for value in possible_results:
        frequency = results.count(value)
        frequencies.append(frequency)

    # Create the interactive histogram.
    title = (
        f"Results of Rolling Two D{num_sides} Dice "
        f"{number_of_rolls:,} Times"
    )
    labels = {
        "x": "Sum of Two Dice",
        "y": "Frequency of Result",
    }

    figure = px.bar(
        x=list(possible_results),
        y=frequencies,
        title=title,
        labels=labels,
    )
    figure.update_layout(xaxis_dtick=1)
    figure.write_html(output_file)

    print(f"Created {output_file}")


create_dice_chart(
    num_sides=6,
    number_of_rolls=10_000,
    output_file="two_d6_histogram.html",
)

create_dice_chart(
    num_sides=8,
    number_of_rolls=10_000,
    output_file="two_d8_histogram.html",
)