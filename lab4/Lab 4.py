import math 
import matplotlib.pyplot as plt

def get_filename():
    """"Prompt the user for a csv file name to read."""
    filename = input('Which csv file should be analyzed? ')
    return filename


def read_file(filename): 
    """Reads the contents of the specified CSV file. 
    Returns its lines as a list."""
    
    try: 
        with open(filename, 'r') as file:
            lines = file.readlines()
    except FileNotFoundError:
        print('File not found. Check the filename. It must end with ".csv"')
        return None # Exit the function and return None. 
    except IOError: 
        print("There is issues reading the file.")
        return None # Exit the function and return None. 
    return lines


def split_lines(lines): 
    """"Splits each line of the provided CSV file into elements.
    Returning a list of lists where each inner list contains the columns from one line."""
    
    # Store lines 
    split_columns = [] 
    
    # Splits each line into columns.  
    for line in lines: 
        columns = line.strip().split(',') # removes whitespace and separetes elements. 
        split_columns.append(columns) # adds elements from line to list. 
            
    return split_columns # Returns the list of valid lines. 


def validate_data(split_columns):
    """Validates that each row has exactly 4 columns. 
    Also validates that the data in each column can be converted to the appropriate types.
    Returns a list of valid data rows, or prints warnings for invalid data."""
    
    valid_data = []
    
    # See if right amount of values per row 
    for columns in split_columns: 
        if len(columns) != 4: # There must be 4 elements for the operation to work properly. 
            print("Skipping line due to incorrect number of columns", str(columns))
            continue
        
        # Converting to right data types
        try: 
            batch_identifier = int(columns[0])
            x_value = float(columns[1]) 
            y_value = float(columns[2]) 
            measurement_value = float(columns[3])
            
            valid_data.append([batch_identifier, x_value, y_value, measurement_value])

        except ValueError:
            print("Warning: wrong input format for entry: ", str(columns))
        except IndexError: 
            print("Warning: wrong input format for entry: ", str(columns))

    return valid_data


def group_data(valid_data): 
    """Groups the valid data by batch identifier and stores it in a dictionary. 
    Each batch is represented by a list of (x, y, measurement_value) tuples.
    The dictionary is then sorted by batch identifier.""" 
    
    batch_dictionary = {} # Store data grouped by batch. 
    
    for columns in valid_data: 
        batch_identifier = columns[0]
        x_value = columns[1] 
        y_value = columns[2]
        measurement_value = columns[3]
            
        # Add values to batch_dictionary
        if batch_identifier not in batch_dictionary: 
            batch_dictionary[batch_identifier] = [] # Initialize empty list for this batch. 
        
        batch_dictionary[batch_identifier].append((x_value, y_value, measurement_value))

    return batch_dictionary 


def calculate_average(batch_dictionary):
    """Calculates the average of measurement values for data points. 
    The points is located inside the unit circle (x² + y² ≤ 1) for each batch.
    Returns a dictionary with the batch identifier as the key. 
    The average measurement value is the value."""     
    
    batch_averages = {}
    
    for batch_identifier, sample in batch_dictionary.items(): 
        samples_count = 0 
        sum_values = 0 

        # Finds values within unit circle. 
        for (x, y, measurement_value) in sample:
            if x**2 + y**2 <= 1:
                sum_values += measurement_value
                samples_count += 1
        
        # Calculates average for observation within unit circle 
        if samples_count > 0: 
            average = sum_values / samples_count
            
        else: 
            print("No measurements within unit circle for batch ", str(batch_identifier))
            average = None
            
        batch_averages[batch_identifier] = average

    return batch_averages


def get_average_output(batch_averages):
    """Returns a string with the batch average results, sorted by batch identifier."""
    
    # Kontroll om batch_averages är None, på grund av fel i föregående funktion.
    if batch_averages is None: 
        return "No valid batch averages to display."
    
    # Sortera batch_averages baserat på batch_identifier
    sorted_batch_averages = sorted(batch_averages.items())
    
    output = "Batch\t Average\n"
    for batch_identifier, batch_average in sorted_batch_averages:
        output += str(batch_identifier) + "\t" + str(batch_average) + "\n"
    
    return output


def create_lists(batch_dictionary): 
    """Converts batch dictionary into separate lists."""

    batch_identifiers = [] 
    x_values = [] 
    y_values = [] 
    measurement_values = [] 
    
    for batch, data in batch_dictionary.items(): 
        for x_value, y_value, measurement_value in data: 
            batch_identifiers.append(batch)
            x_values.append(x_value)
            y_values.append(y_value)
            measurement_values.append(measurement_value)
            
    return batch_identifiers, x_values, y_values, measurement_values


def plot_data(batch_identifiers, x_values, y_values, measurement_values, filename):
    """    Generates and displays a scatter plot of data points within the unit circle, 
    with the color of each point representing its measurement value.
    Saves the plot as a PDF with the specified filename.

    Parameters:
    - batch_identifiers (list[int]): A list of batch identifiers corresponding to each data point.
    - x_values (list[float]): A list of x-coordinate values for each data point.
    - y_values (list[float]): A list of y-coordinate values for each data point.
    - measurement_values (list[float]): A list of measurement values corresponding to each data point.
    - filename (str): The name of the file (without extension) to save the plot as a PDF.
    """

    # Calculate 150 coordinates to draw the circle
    angles = [ n/150 * 2 * math.pi for n in range(151) ]
    x_coords = [ math.cos(a) for a in angles ]
    y_coords = [ math.sin(a) for a in angles ]

    # Draw the circle
    plt.plot(x_coords,y_coords, color='blue', label='Unit Circle')
    
    # Plot the data points and use different colors for different batches
    scatter = plt.scatter(
    x_values, y_values, 
    c=batch_identifiers, 
    cmap='tab10', s=50)

    # Add labels with measurement values next to each point
    for i in range(len(x_values)):
        plt.text(x_values[i], y_values[i], str(measurement_values[i]), fontsize=8, ha='right')

    # Label the axes
    plt.xlabel('X')
    plt.ylabel('Y')

    # Add title
    plt.title('Data points with measurement values')

    # Save the plot as a PDF
    plt.savefig(filename + ".pdf")
    
    # Display the plot
    plt.show()


def main():
    """
    Main function that orchestrates the flow of the program:
    - Prompts for a CSV filename
    - Reads and processes the file
    - Validates and groups the data
    - Calculates batch averages
    - Prints results and generates a plot.
    """

    filename = get_filename()
    lines = read_file(filename)
    if lines is None:
        print("Program terminated due to file reading error.")
        return  # Exits program

    split_columns = split_lines(lines)
    valid_data = validate_data(split_columns)
    
    if not valid_data:
        print("No valid data found. Exiting program.")
        return  # Exits program
    
    batch_dictionary = group_data(valid_data) 
    batch_averages = calculate_average(batch_dictionary)
    batch_identifiers, x_values, y_values, measurement_values = create_lists(batch_dictionary)

    # Get the output string of averages
    average_output = get_average_output(batch_averages)
    
    # Print the result in main
    print(average_output)

    # Plot data in unit circle 
    plot_data(batch_identifiers, x_values, y_values, measurement_values, "unit_circle_" + filename)
    
    
# Start the program
if __name__ == '__main__':
    main()

# Code has been created with help of input from DeepSeek and ChatGPT. 