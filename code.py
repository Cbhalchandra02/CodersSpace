import pandas as pd
import argparse
import json

def load_csv_file(file_path):
    # Load the CSV file
    df = pd.read_csv(file_path, low_memory=False)
    return df

def filter_data(df, cycle_start, cycle_end):
    # Convert the 'Date-Time' column to datetime format
    df['Date-Time'] = pd.to_datetime(df['Date-Time'], errors='coerce')
    # Filter the data based on the cycle start and end dates
    df = df[(df['Date-Time'] >= cycle_start) & (df['Date-Time'] <= cycle_end)]
    return df

def compute_total_cpu_hours(df):
    # Compute the sum of cpu_hours for each user
    result = df.groupby(['Date-Time', 'User'])['cpu_hours'].sum().reset_index()
    result = result.rename(columns={'cpu_hours': 'total_cpu_hours'})
    result = result[result['total_cpu_hours'] != 0]
    return result

def write_to_json(df, file_path):
    # Convert DataFrame to JSON
    json_data = df.to_json(orient='records')
    # Write JSON data to a file
    with open(file_path, 'w') as file:
        file.write(json_data)

def main():
    # Create argument parser
    parser = argparse.ArgumentParser(description='Compute total CPU hours and set priority based on command-line arguments.')
    parser.add_argument('start_date', type=str, help='Cycle start date')
    parser.add_argument('end_date', type=str, help='Cycle end date')
    parser.add_argument('limit', type=float, help='Limit for total CPU hours')
    parser.add_argument('input_file', type=str, help='Path to the input CSV file')
    parser.add_argument('output_file', type=str, help='Path to the output JSON file')
    # Parse command-line arguments
    args = parser.parse_args()
    # Read the command-line arguments
    cycle_start = pd.to_datetime(args.start_date)
    cycle_end = pd.to_datetime(args.end_date)
    limit = args.limit
    input_file = args.input_file
    output_file = args.output_file
    # Load the CSV file
    df = load_csv_file(input_file)
    # Filter the data based on the cycle start and end dates
    df = filter_data(df, cycle_start, cycle_end)
    # Compute total CPU hours
    result = compute_total_cpu_hours(df)
    # Set the priority based on total_cpu_hours and limit
    result['priority'] = result['total_cpu_hours'].apply(lambda x: 200 if x < limit else 100)
    # Reset the index to start from 1
    result = result.reset_index(drop=True)
    # Write the result DataFrame to a JSON file
    write_to_json(result, output_file)
    # Print the result
    print(result)

if __name__ == '__main__':
    main()
