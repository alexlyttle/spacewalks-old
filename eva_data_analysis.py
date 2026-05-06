import matplotlib.pyplot as plt
import pandas as pd


def read_json_to_dataframe(input_file):
    """Read data from JSON file and preprocess it into a pandas.DataFrame.
    
    Converts the 'eva' column from string to float and removes records with
    missing 'duration' or 'date'.

    Args:
        input_file (file or str): A file object for the JSON data.

    Returns:
        pandas.DataFrame: A DataFrame containing the cleaned EVA data.
    """
    # Load and preprocess the Extra Vehicular Activity (EVA) data
    print(f"Reading JSON file {input_file.name}")
    eva_df = pd.read_json(input_file, convert_dates=['date'], encoding='ascii')
    eva_df['eva'] = eva_df['eva'].astype(float)  # Convert from string to float
    eva_df.dropna(axis=0, subset=['duration', 'date'], inplace=True)  # Remove incomplete records
    return eva_df


def write_dataframe_to_csv(df, output_file):
    """Write the cleaned DataFrame to a CSV file.
    
    Args:
        df (pandas.DataFrame): The DataFrame to be saved.
        output_file (file or str): A file object for the output CSV file.
    """
    # Save the cleaned data to a new CSV file
    print(f"Saving data to CSV file {output_file.name}")
    df.to_csv(output_file, index=False, encoding='utf-8')


def plot_cumulative_time_in_space(df, graph_file):
    """Plot cumulative time spent in space over the years and save the graph as
    an image file.

    Calculates the cumulative time spent in space by converting the 'duration'
    column from "HH:MM" format to hours.

    Plots the cumulative time against the 'date' column and saves the graph to
    the specified file path.

    Args:
        df (pandas.DataFrame): The DataFrame containing the EVA data.
        graph_file (str): The file path for saving the graph image.
    """
    # Create new columns to use in the graph
    df['duration_hours'] = df['duration'].str.split(":").apply(lambda x: int(x[0]) + int(x[1])/60)
    df['cumulative_time'] = df['duration_hours'].cumsum()

    # Plot the cumulative time spent in space over the years
    print(f"Plotting cumulative EVA time and saving graph to {graph_file}")
    plt.plot(df['date'], df['cumulative_time'], 'ko-')
    plt.xlabel('Year')
    plt.ylabel('Total time spent in space to date (hours)')
    plt.tight_layout()
    plt.savefig(graph_file)
    plt.show()


print("--START--")

# Data source: https://data.nasa.gov/resource/eva.json (with modifications)
input_file = open('./eva-data.json', 'r', encoding='ascii')
output_file = open('./eva-data.csv', 'w', encoding='utf-8')
graph_file = './cumulative_eva_graph.png'

eva_df = read_json_to_dataframe(input_file)

write_dataframe_to_csv(eva_df, output_file)

eva_df.sort_values('date', inplace=True)

plot_cumulative_time_in_space(eva_df, graph_file)

print("--END--")
