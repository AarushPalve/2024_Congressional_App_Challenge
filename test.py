import csv

def modify_last_column(input_file, output_file):
    with open(input_file, mode='r', newline='') as infile:
        reader = csv.reader(infile)
        data = list(reader)

        # Modify the last column of each row
        for row in data[1:]:  # Skip header row
            if len(row) > 0:
                row[-1] = row[-1].split('_', 1)[1]
                print(row[-1])

        # Write the modified data to a new CSV file
        with open(output_file, mode='w', newline='') as outfile:
            writer = csv.writer(outfile)
            writer.writerows(data)

# Define input and output file paths
input_file = 'Data.csv'
output_file = 'Modified_Data.csv'

# Modify the last column and save the new CSV
modify_last_column(input_file, output_file)
print("dnoe")