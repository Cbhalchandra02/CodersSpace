import csv
from pathlib import Path


def log_line(line, writer):
    if 'user' in line.lower():
        fields = line.split(";")
        if len(fields) >= 4:
            try:
                date_time = fields[0].strip()
                user = fields[3].split(" ")[0].split("=")[1].strip()
                group = fields[3].split(" ")[1].split("=")[1].strip()
                queue = fields[3].split(" ")[5].split("=")[1].strip()
                nodes = fields[3].split(" ")[13].split("=")[1].strip()
                exit_status = fields[3].split(" ")[-8].split("=")[1].strip()
                cput = fields[3].split(" ")[-6].split("=")[1].split(":")[0].strip()
                mem = float(fields[3].split(" ")[-5].split("=")[1].strip().replace('kb', '')) / (1024 * 1024)
                ncpus = fields[3].split(" ")[-4].split("=")[1].strip()
                vmem = float(fields[3].split(" ")[-3].split("=")[1].strip().replace('kb', '')) / (1024 * 1024)
                walltime = fields[3].split(" ")[-2].split("=")[1].split(":")[0].strip()
                cpuhrs = int(walltime) * int(ncpus)
                row = [
                    date_time,
                    user,
                    group,
                    queue,
                    nodes,
                    exit_status,
                    cput,
                    mem,
                    vmem,
                    ncpus,
                    walltime,
                    cpuhrs
                ]
                writer.writerow(row)
            except (IndexError, ValueError):
                # If an exception occurs, we simply return None and don't write the row
                return None


def process_log_files(log_directory, output_file):
    fieldnames = [
        "Date-Time",
        "User",
        "Group",
        "Queue",
        "Resource_List.nodes",
        "Exit_status",
        "resources_used.cput",
        "resources_used.mem",
        "resources_used.vmem",
        "resources_used.ncpus",
        "resources_used.walltime",
        "cpu_hours"
    ]

    with open(output_file, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(fieldnames)
        for log_file in Path(log_directory).iterdir():
            if log_file.is_file():
                with open(log_file, "r", encoding="latin-1") as file:
                    for line in file:
                        log_line(line, writer)


def update_result_file(log_directory, result_file):
    with open(result_file, "r") as csvfile:
        existing_data = list(csv.reader(csvfile))

    with open(result_file, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(existing_data)
        for log_file in Path(log_directory).iterdir():
            if log_file.is_file():
                with open(log_file, "r", encoding="latin-1") as file:
                    for line in file:
                        log_line(line, writer)


def main():
    log_directory = "cd /var/spool/torque/server_priv/"  # Replace with the actual path to your log directory
    result_file = "cd /var/spool/torque/python_codes/output.csv"  # Replace with the actual path to your result file

    # Process or update log files based on the file existence
    if not Path(result_file).is_file():
        # If the result_file doesn't exist, process the log files for the first time
        process_log_files(log_directory, result_file)
    else:
        # If the result_file exists, update it with new log data
        update_result_file(log_directory, result_file)


if __name__ == "__main__":
    main()

