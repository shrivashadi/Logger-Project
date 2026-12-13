import pandas as pd
import random
import logging
import string
import numpy as np
import matplotlib.pyplot as plt
from Log_Genrator import generate_log_entry, write_logs_to_file

def generate_log_entry():
    """
    Generate a random log entry with a timestamp, log level, action and user.
    """

    timestamp = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    log_levels = random.choice(["INFO", "DEBUG", "ERROR", "WARNING"])
    action = random.choice(["Login", "Logout", "Data Request", "File Upload", "Download", "Error"])
    user = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"{timestamp} - {log_levels} - {action} - User: {user}"

# Fuction to write logs to a file
def write_logs_to_file(log_filename, num_entries=100):
    """
    Write the specified number of logs is the given file
    """
    try:
        with open(log_filename, 'w') as file:
            for _ in range(num_entries):
                log = generate_log_entry()
                file.write(log + '\n')

        print(f"Logs have been successfully written to the file {log_filename}.")
    except Exception as e:
        logging.error(f"Error in write_logs_to_file {e}")
        print("An error accoured while writing logs to the file.")

# Fuction to read the log file and process it
def load_and_process_logs(log_filename="generated_logs.txt"):
    """
    Loads and processes the logs from the given file, cleaning and parsing the timestamp.
    """
    try:
        # Read the log file into a pandas DataFrame
        df = pd.read_csv(log_filename, sep=" - ", header=None, names=["Timestamp", "Log Level", "Action", "User"], engine='python')
        # Clean and trim spaces around the timestamp
        df["Timestamp"] = df["Timestamp"].str.strip()

        # Conver the Timestamp column to datetime
        df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors='coerce')

        # Drop rows with invalid timestamps
        df = df.dropna(subset=["Timestamp"])

        if df.empty:
            print("No valid data found after timestamp conversion.")
        else:
            print("Data after timestamp conversion:")
            print(df.head())

        # Set the timestamp column as the index for time-vased operations/calculations
        df.set_index("Timestamp", inplace=True)

        return df
    except Exception as e:
        print(f"Error processing log file: {e}")
        return None

# function to perform basic statistical analysis using pandas and numpy
def analyze_data(df):
    """
    Performs the basic analysis, such as counting log levels and actions, compuing basic statistics such as mean max etc.
    """
    try:
        if df is None or df.empty:
            print("No data available for analysis.")
            return None, None

        # Count the occurrences of each log level
        log_level_counts = df['Log Level'].value_counts()

        # Count the occurrences of each action
        action_counts = df['Action'].value_counts()

        log_count = len(df)  # Total number of logs
        unique_users = df['User'].nunique()  # Total number of unique users
        logs_per_day = df.resample('D').size()  # Number of logs per day

        # Averages of actions per day
        average_logs_per_day = logs_per_day.mean()

        # Max log per day
        max_logs_per_day = logs_per_day.max()

        # Display the summary statistics
        print("\nLog Level Counts: \n", log_level_counts)
        print("\nAction Counts: \n", action_counts)
        print(f"\nTotal number of logs: {log_count}")
        print(f"Total number of unique users: {unique_users}")
        print(f"Average logs per day: {average_logs_per_day:.2f}")
        print(f"Maximum logs in a single day: {max_logs_per_day}")

        # Create a dictionary to return the analysis results
        stats = {
            "Log Level Counts": log_level_counts,
            "Action Counts": action_counts,
            "Log Count": log_count,
            "Unique Users": unique_users,
            "Average Logs Per Day": average_logs_per_day,
            "Maximum Logs Per Day": max_logs_per_day
        }

        return stats
    except Exception as e:
        print(f"Error analyzing data: {e}")
        return None

# Fuction to visualize the data using matplotlib
def visualize_data(df):
    """
    Visualizes log frequency trends over time using matplotlib.
    """
    try:
        logs_by_day = df.resample('D').size()

        # Plotiting log frequency over time using Matplotlib
        plt.figure(figsize=(10, 5))
        plt.plot(logs_by_day.index, logs_by_day.values, marker='o', linestyle='-', color='b')
        # Custmize the plot
        plt.title("Log Frequency over time")
        plt.xlabel('Date')
        plt.ylabel('Number of Logs')
        plt.xticks(rotation=45)
        plt.grid(True)

        # Show the plot
        plt.show()

    except Exception as e:
        print(f"Error visualising data: {e}")

log_filename = "generated_logs.txt"  # Assumed that this file exists

# Step 1: write random logs to the file
write_logs_to_file(log_filename, num_entries=200)

# Step 2: Load and processes the logs from the file
df_logs = load_and_process_logs(log_filename)

# Step 3: perform basic analysis on the log data
if df_logs is not None:
    stats = analyze_data(df_logs)

    # Step 4: visulize trends over time
    visualize_data(df_logs)


