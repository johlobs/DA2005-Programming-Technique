class DnaSeq:
    """Class definition for DNA objects, with accession and sequence."""
    
    def __init__(self, accession, seq): #accession is name for DNA-sequence. 
        """Initialize a DnaSeq object with an accesson (name) and a sequence.""" 
        self.accession = accession # The name of the DNA sequence. 
        if self.accession == "" or self.accession is None: 
            raise ValueError("Warning: Accession is empty or None.")
        
        self.seq = seq # seq is the DNA sequence. 
        if self.seq == "" or self.seq is None: 
            raise ValueError("Warning: The sequence is empty or None.")

    def __len__(self):
        """Return the length of the DNA sequence."""
        dna_length = len(self.seq)
        return dna_length

    def __str__(self):
        """Defines how the DnaSeq object is represented as a string."""
        string = "<DnaSeq accession='" + self.accession + "'>"
        return string 
    
    def __repr__(self): 
        """Return a string representation for printing."""
        return self.__str__()


def read_dna( filename ):
    """Reads each line of a file containing DNA sequences. 
    Creates list with DNA-seq objects.  
    Strips newline characters and whitespace. 
    Returns list of DnaSeq objects, each with an accession and a sequence.
    """
    
    object_list = [] # List for DNA sequence objects. 
    
    with open(filename, "r") as out: 
        lines = out.readlines() # reads all lines in file. 
        
        # Skipp empty lines. 
        for line in lines: 
            if line.strip() == "": 
                continue 
            
            # Store accessions in accession
            # Find lines starting ">", which represents the accession on the DNA object. 
            if line[0] == ">": 
                accession = line[1:].strip() # Skips first sig ">" and the following accession in accession. Removes whitespace. 
             
            # If the line is not a accession, it's assumed to be a sequence. 
            else: 
                
                if accession is None:
                    raise ValueError("File format error: sequence line without an accession line.")
                
                sequence = line.strip() # Removes whitespace. Stores the sequence. 
                saved = DnaSeq(accession, sequence) # Using class
                object_list.append(saved) # Add what is saved in accession and sequence to list. 
                
    return object_list


def check_exact_overlap(a, b, minimum_length = 10): # 10 is minimum length. 
    """Find the maximum exact overlap between two DNA sequences.
    
    The function compares the end of sequence `a` with the start of sequence `b` to find the longest
    exact match (overlap) of at least `minimum_length`. It starts by comparing the entire shorter sequence
    and then reduces the length iteratively until a match is found or the minimum length is reached.
    The function returns the length of the maximum exact overlap between the two sequences. Returns 0 if no overlap is found."""
   
   
    # Define shortest sequence for either a or be. 
    maximum_length = min(len(a), len(b)) # There can't be longer overlap than the shortest of eather a or be
    
    # Iterate from the maximum possible overlap length down to the minimum required length.
    for i in range(maximum_length, minimum_length-1, -1): # With -1, iterate backward to find the longest overlap first.
        start_b = b.seq[:i] # First i characters of b. 
        end_a = a.seq[len(a)-i:] # Last i characters of a. 
        
        # If the start of b matches the end of a, return the overlap length.
        if start_b == end_a: 
            return i
    return 0 # If no overlap is found, return 0. 


def overlaps( object_list, check_overlap_func):
    """ 
    Compute overlap lengths between DNA sequences.

    Given a list of DNA sequence objects and an overlap function, this function 
    returns a nested dictionary where each DNA accession (name) is mapped to 
    another dictionary. This inner dictionary contains other DNA accessions as keys 
    and their corresponding overlap lengths as values.

    Args:
        object_list (list): A list of DnaSeq objects.
        check_overlap_func (function): A function that calculates overlap length between two sequences.

    Returns:
        dict: A dictionary where each accession is mapped to another dictionary of overlapping accessions and lengths.
    """
    
    # Dictionary to store overlap information as nested dictionaries. 
    out_dict = {}
    
    # Go through all pairs of DNA sequences.     
    for a in object_list: 
        for b in object_list: 

            # Avoids to compare a sequence with itself. 
            if a == b: 
                continue 
            
            # Calculate overlap between sequences a and b. 
            else: 
                 overlap = check_overlap_func(a, b) # Takes a function to find overlap length. 
                 if overlap > 0: # If there is any overlap in sequence, store it in dictionary.
                 
                    # Initialize the inner dictionary for sequence a if it doesn't exist.
                    if a.accession not in out_dict: # If DNA object not already in dictionary. 
                        out_dict[a.accession] = {} # Create entry for DNA accession to dictionary. 
                    
                    # Store the overlap length for sequence b under sequence a's accession.
                    a_dict = out_dict[a.accession]# Create a_dict, to store b accessions and overlap length. 
                    a_dict[b.accession] = overlap # Stores b accession in a_dict, and store overlap_number in b.
    return out_dict

#
# Testing code. You should not change any code below here. To run the tests
# uncomment the last line in the file.
#
def test_class_DnaSeq():
    s1 = DnaSeq('s1', 'ACGT')
    s2 = DnaSeq('s2', 'ATGTTTGTTTTTCTTGTTTTATTGCCACTAGTCTCTAGTCAGTGTGTTAATCTTACAACCAGAACTCAAT')
    assert len(s1) == 4, 'Your length method (__len__) is not correct.'
    assert len(s2) == 70, 'Your length method (__len__) is not correct.'

    assert str(s1) == "<DnaSeq accession='s1'>", 'The __str__ method is not following the specification.'
    assert str(s2) == "<DnaSeq accession='s2'>", 'The __str__ method is not following the specification.'

    # The rest of this function is verifying that we are indeed raising an exception.
    status = 0
    try:
        s3 = DnaSeq('', 'ACGT')
    except ValueError:
        status += 1
    try:
        s3 = DnaSeq('s3', None)
    except ValueError:
        status += 1

    try:
        s3 = DnaSeq(None, '')
    except ValueError:
        status += 1
    if status != 3:
        raise Exception('class DnaSeq does not raise a ValueError '
                        'exception with initialised with empty '
                        'accession and sequence.')
    print('DnaSeq passed')


def test_reading():
    dna1 = read_dna('ex1.fa')
    assert len(dna1) == 6, 'The file "ex1.fa" has exactly 6 sequences, but your code does not return that.'
    assert list(map(lambda x: x.accession, dna1)) == [f's{i}' for i in range(6)], 'The accessions are not read correctly'

    dna2 = read_dna('ex2.fa')
    assert len(dna2) == 6, 'The file "ex2.fa" has exactly 6 sequences, but your code does not return that.'

    covid = read_dna('sars_cov_2.fa')
    assert len(covid[0].seq) == 29903, 'The length of the genome in "sars_cov_2.fa" is 29903, but your code does not return that.'

    print('read_dna passed')


def test_overlap():
   s0 = DnaSeq('s0', 'AAACCC')
   s1 = DnaSeq('s1', 'CCCGGG')
   s2 = DnaSeq('s2', 'TTATCC')
   s3 = DnaSeq('s3', 'CCAGGG')
   s4 = DnaSeq('s4', 'GGGGGGGGAAAGGGGG')
   s5 = DnaSeq('s5', 'AAATTTTTTTTTTTTTTTTTAT')


   data1 = [s0, s1, s2, s3]
   assert check_exact_overlap(s0, s1, 2) == 3
   assert check_exact_overlap(s0, s1) == 0
   assert check_exact_overlap(s0, s3, 2) == 2
   assert check_exact_overlap(s1, s2, 2) == 0
   assert check_exact_overlap(s2, s1, 2) == 2
   assert check_exact_overlap(s2, s3, 2) == 2
   assert check_exact_overlap(s4, s5, 1) == 0, 'Do not allow "internal" substrings to overlap. s4 and s5 does not have an overlap.'
   assert check_exact_overlap(s4, s5, 2) == 0
   assert check_exact_overlap(s4, s5, 3) == 0
   assert check_exact_overlap(s5, s2, 1) == 4

   res0 = overlaps(data1, lambda s1, s2: check_exact_overlap(s1, s2, 2))
   assert len(res0) == 2, 'You get the wrong number of overlaps'
   assert res0 == {'s0': {'s1': 3, 's3': 2}, 's2': {'s1': 2, 's3': 2}}

   dna_data = read_dna('ex1.fa')
   res1 = overlaps(dna_data, check_exact_overlap)
   assert len(res1) == 5
   for left, right in [('s0', 's1'), ('s1', 's2'), ('s2', 's3'), ('s3', 's4'),
                       ('s4', 's5')]:
       assert res1[left][right], f'Missing overlap of {left} and {right} (in that order)'
   print('overlap code passed')



def test_all():
    test_class_DnaSeq()
    test_reading()
    test_overlap()
    print('Yay, all good')

# Uncomment this to test everything:
test_all()
