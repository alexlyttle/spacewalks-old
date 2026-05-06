import sys
import matplotlib.pyplot as plt
import pandas as pd


def main(input_file, output_file, graph_file):
    """Main function to read EVA data, process it, and generate outputs.

    Args:
        input_file (file or str): A file object for the JSON data.
        output_file (file or str): A file object for the output CSV file.
        graph_file (str): The file path for saving the graph image.
    """
    print("--START--")
    eva_df = read_json_to_dataframe(input_file)
    write_dataframe_to_csv(eva_df, output_file)
    eva_df.sort_values('date', inplace=True)
    plot_cumulative_time_in_space(eva_df, graph_file)
    print("--END--")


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
    print(f"Reading JSON file {input_file}")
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
    print(f"Saving data to CSV file {output_file}")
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
    df = add_duration_hours(df)
    df['cumulative_time'] = df['duration_hours'].cumsum()

    # Plot the cumulative time spent in space over the years
    print(f"Plotting cumulative EVA time and saving graph to {graph_file}")
    plt.plot(df['date'], df['cumulative_time'], 'ko-')
    plt.xlabel('Year')
    plt.ylabel('Total time spent in space to date (hours)')
    plt.tight_layout()
    plt.savefig(graph_file)
    plt.show()


def text_to_duration(duration):
    """
    Convert a text format duration "HH:MM" to duration in hours

    Args:
        duration (str): The text format duration

    Returns:
        duration_hours (float): The duration in hours
    """
    hours, minutes = duration.split(":")
    duration_hours = int(hours) + int(minutes)/6  # there is an intentional bug on this line (should divide by 60 not 6)
    return duration_hours


def add_duration_hours(df):
    """
    Add duration in hours (duration_hours) variable to the dataset

    Args:
        df (pd.DataFrame): The input dataframe.

    Returns:
        df_copy (pd.DataFrame): A copy of df with the new duration_hours variable added
    """
    df_copy = df.copy()
    df_copy["duration_hours"] = df_copy["duration"].apply(
        text_to_duration
    )
    return df_copy


if __name__ == "__main__":
    if len(sys.argv) < 3:
        # Data source: https://data.nasa.gov/resource/eva.json (with modifications)
        input_file = './data/eva-data.json'
        output_file = './results/eva-data.csv'
        print("Input and output files not specified. Using default input and output files.")
    elif len(sys.argv) == 3:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        print(f"Using input file: {input_file} and output file: {output_file}")
    else:
        print("Too many arguments. Please provide input and output file paths only.")
        sys.exit(1)

    graph_file = './results/cumulative_eva_graph.png'
    main(input_file, output_file, graph_file)
