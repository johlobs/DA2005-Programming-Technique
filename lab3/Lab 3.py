
# Functions 

# TASK 1.a INSERTION SORT

def insert_in_sorted(x, sorted_list): 
    """ 
    Takes a list and sorts it in to another already sorted list.
    """
    i = 0 # sorted_list[i], value at index i in sorted list. 
    while i < len(sorted_list): # going through the sorted list until the last value. 
        if sorted_list[i] > x : # Finds values in sorted list that is bigger than x. 
            sorted_list.insert(i, x) # adds x on index i in list.
            return sorted_list # This early return ensures that x is only inserted once. 
        i += 1 # goes to next index position in sorted list, to see if it's bigger than x. 
        
    sorted_list.append(x) # If x is bigger than all i, x is added as last value in list. 
    return sorted_list 


# TASK 1.b INSERTION SORT

def insertion_sort(my_list): 
    """
    Takes a list as input at sorts it, with help from insert_in_sorted. 
    """
    out = [] # creates empty list. 
    for x in my_list: # iterates over elements in my_list. 
        out = insert_in_sorted(x, out) # uses previous function. 
    return out


# TASK 2 FILE HANDLING 

def number_lines(f):
    """
    Adds index number in beginning of each line. 
    """ 
    with open(f, 'r') as h: # opens and reads file, closes. 
        lines = h.readlines() # whole file as list of strings. 
    num_lines = "" # here will the numbered line be saved, before printing it in new file. 
    
    # iterates over each line, in list of strings. 
    for i in range(len(lines)): 
        num_line = str(i) + " " + lines[i] # adds index number, blank space, and string to. 
        num_lines += num_line
    
    # creates new file with new name. 
    newname = "numbered_" + f
    with open(newname, 'w') as output: 
        print(num_lines, file=output)
    return num_lines # returns all the lines in the file, numbered. 


# TASK 3.a SIMPLE TEXT INDEXING

def index_text(filename):
    """
    Identifies on which lines words occur in a file and returns a dictionary. 
    """
    
    # Dictionary to store words and the lines they appear on. 
    index_table = {} # creates an empty dictionary. 
    
    # Opens file reads all lines into a list, closes the file. 
    with open(filename, 'r') as h: # opens file and autamatically closes after reading. 
        lines = h.readlines() # entire file is separeted into a list of strings. 

    # Process each line. 
    for i in range(len(lines)): 
        line = lines[i] # gets current line from list of lines. 
        words = line.split() # splits line into lists of words. 

        # Make sure all words are in dictionary with line index
        for word in words: 
            word = word.lower() # converts to lowercase to ensure case-insensitive matching. 
            if word not in index_table: 
                index_table[word] = [] # adds new word to dictionary. 
            
            indices_list = index_table[word] # gets list of line indices for the word. 
            
            if i not in indices_list: 
                indices_list.append(i) # adds the current line index to word list. 
    
    return index_table


# TASK 3.b SIMPLE TEXT INDEXING

def important_words(an_index, stop_words):
    """  
    Identifies the most frequent words in an text index, excluding the stop words. 
    The frequency of a word is determined by the length of its associated list of line indices.  
    Frequency in this case refers to occurence on most lines.
    """
    # Dictionary for word frequencies.
    new_table = {}
    
    # List to store top five most frequent words.     
    top_five = [] 

    # Exclude stop words and calculate frequency of each word. 
    for word in an_index: # iterate over each word in the input dictionary.   
        if word not in stop_words: # checks if word is not a stop word. 
            row_indices = an_index[word] # gets the list of of line indices for the word.  
            new_table[word] = len(row_indices) # stores the word's frequency. 
    
    # Identify top five words. 
    while len(top_five) < 5 and new_table: # continues until five words are found or the dictionary is empty.  
        most_frequent_word = None
        highest_frequency = 0

        #Find the most frequent word in the dictionary. 
        for word, frequency in new_table.items(): # iterates over each word and its frequency in the dictionary. 
            if frequency > highest_frequency: # checks is the current word has a higher frequency. 
                most_frequent_word = word # update the most frequent word. 
                highest_frequency = frequency # update the highest frequency. 

        # Add the most frequent word to the top five list. 
        top_five.append(most_frequent_word) # adds that word to the list. 
        new_table.pop(most_frequent_word) # removes that word from dictionary to avoid duplicates. 
                
    return top_five # returns a list of the five most frequent words. 


# TASK 3.c SIMPLE TEXT INDEXING

def extended_important(): 
    """
    Asks the user for a text file. 
    Prints the most important words, excluding stop words.
    """
    # List for storing most important words
    important = []
    
    # Defining stop words
    stop_words = ['och', 'jag', 'som', 'det', 'för', 'foer']
    
    # Handle file name
    while True: 
        try: 
            name = input("\nWrite the name of a text file (must end with .txt): ")
            indexed_text = index_text(name) # Tries open file through previous function. 
            break
        except FileNotFoundError: 
            print("\nError: File not found.")  

    # Get and print the important words 
    important = important_words(indexed_text, stop_words)

    return important


# Calls 

# Calls 3.b 
print("\nMost important words in 'sommar.txt':")

summer_index = index_text('sommar.txt')

for w in important_words(summer_index, ['och']):
    print(w)

# Calls 3.c 
print("Most important words in file: ", extended_important())