import json
from PIL import Image, ImageEnhance 

def load(filename):   
    """Load an image from a file. 
    Arg: 
        filename: from the command the user writes.
    Return: 
        image_data: a PIL.Image-object."""
    try: 
        # 
        image_data = Image.open(filename) 
        return image_data
    
    except FileNotFoundError: 
        print(f"Error: the file '{filename}' was not found.")
    except Exception as e:
        print(f"Error loading image: {e}")
    return None

def convert_to_character(brightness_value): 
    """
    Converts greyscale value of a pixel to a ASCII character.
    Args: 
        brightness_value (float): The brightness of a pixel in an image. 
    Returns: 
        A character, representing the brightness of one pixel in an image."""
    
    # Convert to percentage. 
    # The brightness_value is ranging from 0 (black) to 255 (white). 
    percentage = brightness_value/2.55
    
    if percentage < 5: return '%'  # Darkest    
    if percentage < 10: return '@'  
    if percentage < 15: return '#'    
    if percentage < 20: return '§'
    if percentage < 25: return 'W'
    if percentage < 30: return 'M'
    if percentage < 35: return 'X'
    if percentage < 40: return 'H'
    if percentage < 45: return 'D'
    if percentage < 50: return 'I'
    if percentage < 55: return 'i'
    if percentage < 60: return ';'
    if percentage < 65: return ':'
    if percentage < 70: return ','
    if percentage < 75: return '.'
    if percentage < 80: return '´'
    if percentage < 85: return '`'  
    if percentage < 90: return '"'
    if percentage < 95: return "'"
    else: return ' '  # Brightest

def convert_to_ascii(image): 
    """ Converts an image to ASCII art by mapping greyscale pixel values to characters.
    Reading the greyscale level of an image point.
    Gets a numerical value that can be converted into a character. 
    Does this for all rows of an image.
    
    Args:
        image (PIL.Image): The input image in greyscale.
    Returns:
        list: A list of lists, where each sublist represents a row of ASCII characters."""
    ascii_lists = []
    new_width, new_height = image.size
    
    # Iterates through indices on both rows and columns.
    for y in range(new_height): 
        row_list = [] # To store horisontal rows of characters. 
        ascii_lists.append(row_list) 
        for x in range(new_width): # For every y (rows), read x (columns).
            position = (x, y) # y and y is coordinates of a point in the image. 
            brightness_value = image.getpixel(position) # Uses library to read greyscale level. 
            character = convert_to_character(brightness_value) # Converts each pixel to character.
            row_list.append(character)
    return ascii_lists

def print_ascii(ascii_lists): 
    """ Prints ASCII representation of the image.
    Args:
        ascii_lists (list): A list of ASCII character rows representing the image.
    Returns: 
        ascii_art."""
    for row in ascii_lists: 
        ascii_art = ''.join(row)
        print(ascii_art)
    return ascii_art

def save_ascii(ascii_lists, filename):
    """ Saves the ASCII representation to a JSON file.
    Args:
        ascii_lists (list): The ASCII character representation of the image.
        filename (str): The filename to save the ASCII art.
    Returns: ascii_art."""
    with open(filename, "w") as file: 
        for row in ascii_lists:
            ascii_art = ''.join(row)  # Convert row to text
            file.write(ascii_art + "\n")  # Write rot to file + new row
    return ascii_art
        
class Img: 
    """
    Represents an image processed by the program.

    Attributes:
        filename (str): Name of the image file.
        image_data (PIL.Image): The loaded image data.
        alias (str): User-defined alias for the image.
        target_width (int): Width for ASCII rendering.
        target_height (int): Height for ASCII rendering.
        brightness (float): Brightness adjustment factor.
        contrast (float): Contrast adjustment factor."""
    
    def __init__(self, filename, image_data, alias): 
        self.filename = filename 
        self.image_data = image_data
        self.alias = alias
        
        self.target_width = None
        self.target_height = None
        self.set_width(50)
        
        self.brightness = 1.0
        self.contrast = 1.0
    
    def set_width(self, num): 
        """Rescales image based on prompted width.
        Adjusting for capitals being higher than wide."""
        self.target_width = num
        original_width, original_height = self.image_data.size
        quotient = self.target_width / original_width 
        new_height = (original_height * quotient)
        self.target_height = int(new_height * 1/2) # Adjustment for characters not being square. 
    
    def set_height(self, num):    
        """Rescales image based on prompted height.
        Adjusting for capitals being higher than wide."""   
        self.target_height = num
        original_width, original_height = self.image_data.size
        quotient = self.target_height / original_height 
        new_width = (original_width * quotient)
        self.target_width = int(new_width * 2) # Adjustment for characters not being square. 

    def set_brightness(self, num): 
        """Adjust image brightness. 
        An enhancement factor of 0.0 gives a black image, 
        a factor of 1.0 gives the original image, 
        and greater values increase the brightness of the image."""
        self.brightness = num 
        
    def set_contrast(self, num): 
        """Adjust image contrast. 
        An enhancement factor of 0.0 gives a solid gray image, 
        a factor of 1.0 gives the original image, 
        and greater values increase the contrast of the image."""
        self.contrast = num
        
    def make_grey(self):      
        """Converting to greyscale.
        Adjust image brightness if user has prompted to do so."""
        
        grey_image = self.image_data.convert(mode='L') 
        
        # Adjusts brightness of image
        enhancer = ImageEnhance.Brightness(grey_image)
        grey_image = enhancer.enhance(self.brightness)
        
        # Adjusts contrast of image
        enhancer = ImageEnhance.Contrast(grey_image) 
        grey_image = enhancer.enhance(self.contrast)
        
        return grey_image # Return the image object. 
        
    def render(self): 
        """Converts image to ASCII art."""
        grey_image = self.make_grey() # Uses PIL function to create grey image.
        scaled_image = grey_image.resize((self.target_width, self.target_height))
        ascii_lists = convert_to_ascii(scaled_image) # Converts each pixel to character, based on lightness.
        return ascii_lists
      
    def printing(self): 
        """Prints ASCII art."""
        ascii_lists = self.render() 
        print_ascii(ascii_lists) 
    
    def print_info(self): 
        """Lists loaded images and their characteristics, for printing info."""
        
        width, height = self.image_data.size 
        
        print(f"    filename: {self.filename}")
        print(f"    size: ({width}, {height}) px.")
        print(f"    target size: {self.target_width, self.target_height}")
        print(f"    brightness: {self.brightness}")
        print(f"    contrast: {self.contrast}")

    def saving_ascii(self, filename): 
        "Saves ASCII art in under filename, ending '.txt'."
        ascii_lists = self.render() 
        save_ascii(ascii_lists, filename)
        print(f"ASCII art saved as {filename}")

class Register: 
    """ Manages a collection of stored images using a dictionary, 
    where aliases act as keys for easy retrieval.

    Attributes:
        storage (dict): A dictionary mapping aliases (str) to image objects.

    Methods:
        add_image(alias, image):
            Adds an image to the register with a specified alias.
        
        remove_image(alias):
            Removes an image from the register if the alias exists.
        
        get_image(alias):
            Retrieves an image from the register using its alias."""
        
    def __init__(self): 
        self.storage = {}
    
    def add_image(self, alias, image): 
        """Adds an image to the register."""
        self.storage[alias] = image
    
    def remove_image(self, alias): 
        """Removes an image from the register."""
        if alias in self.storage:
            del self.storage[alias]
    
    def get_image(self, alias): 
        """Retrieves an image from the register by alias."""
        return self.storage.get(alias)


def load_image_option(parts, register):     
    """ Loads an image, creates an Img object, 
    adds it to the register, and updates the current image.  
    This function runs when the user inputs a command starting with 'load image'.  

    Supported commands:
        - 'load image {filename}': Loads an image and uses the filename as the alias.
        - 'load image {filename} as {alias}': Loads an image with a custom alias.  

    Args: 
        parts (list): A list containing the parsed user command.
        register (Register): An instance of the Register class that manages stored images.

    Returns: 
        Img: The newly loaded Img object, or None if loading fails."""

    if len(parts) < 3:
        print("Error: Not enough arguments. Command should be 'load image {filename}' or 'load image {filename} as {alias}'.")
        return None
    filename = parts[2]
    
    # Extract filename and perhaps alias
    if len(parts) == 3: # "load image {filename}"
        alias = filename
    if len(parts) == 5 and parts[3] == "as": # "load image {filename} as {alias}." 
        alias = parts[4]  
    
    # Extract file data 
    image_data = load(filename) 
    if image_data is None: 
        print("Error: Image data is invalid or could not be loaded.")
        return None
    else: 
        new_image = Img(filename, image_data, alias) # Creates individual image from the class Img. 
        register.add_image(alias, new_image) # Adds to register, alias is the key and new image is the image. 
        current = new_image # Latest prompted image saved as current. 
        return current

def restore_image(metadata): 
    """Creates an Img object from metadata.
    Args:
        metadata (dict): A dictionary containing image metadata.
    Returns:
        Img: The created image object, or None if the image could not be loaded."""
    alias = metadata["alias"]
    filename = metadata["filename"]
    
    # Load the image data
    image_data = load(filename)
    
    if image_data:
        # Create a new Img object
        new_image = Img(filename, image_data, alias)
        
        # Set image properties from the session data
        new_image.set_width(metadata["target_width"])
        new_image.set_height(metadata["target_height"])
        new_image.set_brightness(metadata["brightness"])
        new_image.set_contrast(metadata["contrast"])   
        return new_image
    return None

def reload_session_data(filename): 
    """Loads session data from a JSON file.
    Args:
        filename (str): The name of the file containing the session data.
    Returns:
        dict: The session data as a dictionary."""
    try:
        with open(filename, "r") as file:
            session_data = json.load(file)  # Load the session data as a dictionary
            return session_data
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except json.JSONDecodeError:
        print(f"Error: The file '{filename}' is not a valid JSON file.")
    except Exception as e:
        print(f"Error loading session: {e}")
    return None

def restore_session_images(session_data, register): 
    """Loads images from session data and adds them to the register.
    Args:
        session_data (dict): The session data containing image metadata.
        register (Register): The register to add the images to."""
    # Load images from session data
    for metadata in session_data["images"]:  # Iterate over the list of image dictionaries
        new_image = restore_image(metadata)
        if new_image: 
            register.add_image(metadata["alias"], new_image) # Add the image to the register

def reset_current(session_data, register): 
    """Sets the current image based on the session data.
    Args:
        session_data (dict): The session data containing the current image alias.
        register (Register): The register containing the loaded images.
    Returns:
        Img: The current image, or None if no current image is specified.
    """        
    # Set the current image
    current = session_data["current"]
    if current:
        current = register.get_image(current)
    return current

def reload_session(filename, register, current):
    """Reloads a session from a JSON file.
    Prompt: load session {filename}
    Args:
        filename (str): The name of the file containing the session data.
        register (Register): The register to store the loaded images.
        current (Img): The current image before reloading.
    Returns:
        tuple: containing the updated register and current image."""
    
    session_data = reload_session_data(filename)
    if not session_data:
        return register, None
    
    register.storage.clear()
    restore_session_images(session_data, register)
    current = reset_current(session_data, register)
    
    print("Session reloaded successfully.")
    return register, current

def render_current(current): 
    """Renders the current image as ASCII art and prints it to the console.  

    This function checks if a current image is loaded, and if so, it calls the 
    `printing` method on the image to render and display it as ASCII art.  

    Args:  
        current (Img or None): The current image to be rendered. If no image is loaded, it prints an error message.  

    Returns:  
        None: This function only prints the ASCII art and does not return any value."""
    if current is None: 
        print("No image loaded.") 
    else: 
        current.printing() # Renders ascii art

def render_alias(register, alias): 
    """ Renders an image by its alias and prints the ASCII art to the console.  
    
    This function retrieves the image from the register using the provided alias, 
    converts it to ASCII, and prints the result in the console.  
    
    Args:  
        register (Register): The image register containing loaded images.  
        alias (str): The alias of the image to be rendered and printed.  
    
    Returns:  
        None: This function only prints the ASCII art and does not return any value. """
    if alias not in register.storage: 
        print("No such image saved in register.")
    else: 
        image = register.get_image(alias) # finds image with that alias in register
        image.printing() # uses render function in Img class

def render_to_file(register, alias, filename): 
    """ Renders the image with the given alias and saves the result as an ASCII file.  
    
    This function retrieves the image from the register using the provided alias, 
    converts it to ASCII, and then saves the output to a specified file.  
    
    Args:  
        register (Register): The image register containing loaded images.  
        alias (str): The alias of the image to be rendered.  
        filename (str): The name of the file where the rendered ASCII art will be saved.  
    
    Returns:  
        None: This function saves the rendered image to a file and has no return value.  
    """
    if alias not in register.storage: 
        print("No such image saved in register.")
    else: 
        image = register.get_image(alias) # finds image with that alias in register
        image.saving_ascii(filename)

def render_options(command, register, current): 
    """ 
    Handles user commands that start with 'render' and performs the appropriate rendering action.  

    Supported commands:  
        - 'render': Renders the current image.  
        - 'render {alias}': Renders a specific image from the register.  
        - 'render {alias} to {filename}': Saves the rendered image to a file.  

    Args:  
        command (str): The full user command string.  
        register (Register): The image register containing loaded images.  
        current (Img or None): The currently selected image.  

    Returns:  
        Img or None: The current image after rendering, or None if an error occurs.  
    """

    parts = command.split()
    
    # Render the current image 
    if len(parts) == 1: # "render"
        render_current(current)

    # Render image in register
    elif len(parts) == 2: # "render {alias}"
        alias = parts[1]
        render_alias(register, alias)

    # Render image to file 
    elif len(parts) == 4: # "render {alias} to {filename}"
        alias = parts[1]
        filename = parts[3]
        render_to_file(register, alias, filename)
         
    return current

def set_alias(register, filename, alias):
    """Sets a new alias for an image in the register.
    Args:
        register (Register): The register containing all loaded images.
        filename (str): The current filename (or alias) of the image.
        new_alias (str): The new alias to set.
    
    Returns:
        Img: The image object with the updated alias.
    """
    image = register.get_image(filename) # Gets image from register
    image.alias = alias # Update the alias for the image
    register.add_image(alias, image) # Add image in register, with new alias
    register.remove_image(filename) # Removes old alias and its image from register, to avoid duplicate and errors.
    current = image
    
    return current 

def set_number(register, alias, instruction, num): 
    """ 
    Modifies an image's properties such as width, height, brightness, or contrast.  
    The function retrieves the image from the register using its alias and applies the requested modification.  

    Supported commands:  
        - 'set {alias} width {num}': Sets the image width to {num} pixels.  
        - 'set {alias} height {num}': Sets the image height to {num} pixels.  
        - 'set {alias} brightness {num}': Adjusts the image brightness (float value).  
        - 'set {alias} contrast {num}': Adjusts the image contrast (float value).  

    Args:  
        register (Register): The image storage system where images are stored.  
        alias (str): The alias of the image to modify.  
        instruction (str): The property to modify ('width', 'height', 'brightness', or 'contrast').  
        num (int or float): The new value to apply.  

    Returns:  
        Img: The modified image object, or None if the alias is not found or an invalid instruction is provided. """
    if alias not in register.storage: 
        print("No such image loaded.")
        return
    image = register.get_image(alias) # Gets image that belongs to alias.
    
    if instruction == "width": # set {alias} width {num}
        num = int(num)
        image.set_width(num)
    elif instruction == "height": # set {alias} height {num} 
        num = int(num)
        image.set_height(num)
    elif instruction == "brightness": # set {alias} brightness {num} 
        num = float(num)
        image.set_brightness(num)
    elif instruction == "contrast": # set {alias} contrast {num}
        num = float(num)
        image.set_contrast(num)
    else: 
        print("Try another command.")
    current = image      
    return current 

def set_options(parts, register):
    """ 
    Processes user commands that start with 'set' and modifies image properties accordingly.  

    Supported commands:  
        - 'set {filename} as {alias}': Assigns an alias to an image.  
        - 'set {alias} width {num}' 
        - 'set {alias} height {num}' 
        - 'set {alias} brightness {num}' 
        - 'set {alias} contrast {num}' 

    Args:  
        parts (list): A list containing the parsed user command.  
        register (Register): The image register where images are stored.  

    Returns:  
        Img or None: The modified image object, or None if the command is invalid."""
    instruction = parts[2] # Extract instruction from command 
    if instruction == "as": # set {filename} as {alias}
        filename = parts[1] # Extract filename from command 
        alias = parts[3] # Extract alias from command 
        current = set_alias(register, filename, alias)
    if len(parts) == 4: # set {alias} instruction {num}
        alias = parts[1] # Extract alias from command 
        num = (parts[3]) # Extract number from command 
        current = set_number(register, alias, instruction, num)   
    return current 

def print_option(register, current): 
    """This function runs if the user prompts 'info'. 
    Information about the images in the register will be prompted.
    Args: 
        register: containing images.
        current: current image. 
            """
    print("=== Current session ===")
    print("Images: ")
    for alias in register.storage: 
        print(alias)
        image = register.get_image(alias) # Gets Img (class) from each alias in register. 
        image.print_info() # The image has the function to find its info. 
    if current is not None: 
        alias = current.alias
        print(f"Current image: {alias}")    
    else: 
        print("Command not found.")

def save_session(filename, register, current):
    """ 
    Saves the current session to a JSON file, including metadata about loaded images.  

    The saved session includes:  
        - The alias of the currently active image.  
        - A list of all loaded images with their properties (alias, filename, width, height, brightness, contrast).  
    
    Args:  
        filename (str): The name of the file to save the session to.  
        register (Register): The image register containing loaded images.  
        current (Img or None): The currently selected image.  
    
    Returns:  
        dict: The session data dictionary containing image metadata."""
                
    # Create dictionary to store session data
    session_data = {}
    session_data["current"] = current.alias
    session_data["images"] = [] 

    # Add metadata for each image in the register
    for alias, image in register.storage.items(): # Iterates over images in register
        metadata = {}
        
        # Add image properties to the dictionary
        metadata["alias"] = alias
        metadata["filename"] = image.filename
        metadata["target_width"] = image.target_width
        metadata["target_height"] = image.target_height
        metadata["brightness"] = image.brightness
        metadata["contrast"] = image.contrast

        # Add this image's metadata to the list of images
        session_data["images"].append(metadata)
        
    # Save data to file
    try:
        with open(filename, "w") as file:
            json.dump(session_data, file, indent=4)
        print(f"Session saved as '{filename}'.")      
    except Exception as e:
        print(f"Error saving session: {e}")
        
    return session_data  

def main(): 
    """ Entry point for the ASCII Art Studio program.  
    Handles user input and executes corresponding commands in a loop.  

    Supported commands:  
        - 'quit': Exits the program.  
        - 'render ...': Renders the current image with various options.  
        - 'load image {filename}': Loads an image into the register.  
        - 'load session {filename}': Loads a saved session.  
        - 'set ...': Modifies an image's properties (e.g., width, brightness).  
        - 'save session as {filename}': Saves the current session.  
        - 'info': Displays details about the current image.  

    The program continuously prompts the user for commands until 'quit' is entered."""
    
    print("Welcome to ASCII Art Studio!")
    register = Register() # Maps alias (string) to Img (class).
    current = None
    
    while True: 
        command = input("AAS: ") 
        parts = command.split()
        
        if command == "quit": 
            print("Bye!")
            break 
        
        elif command.startswith("render"): 
            current = render_options(command, register, current)
        
        elif command.startswith("load image"): 
            current = load_image_option(parts, register)
            
        elif command.startswith("load session"): # load session {filename}
            filename = parts[2] # Extract filename from command 
            register, current = reload_session(filename, register, current)
        
        elif command.startswith("set"): 
            current = set_options(parts, register)

        elif command.startswith("save session as"): # "save session as {filename}"
            filename = parts[3] # Extract filename from command 
            filename = save_session(filename, register, current)
            
        elif command == "info": 
            print_option(register, current)
        
        else: 
            print("Try another command.")

# Call program
if __name__ == '__main__':
    main()

