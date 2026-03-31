import unittest
from PIL import Image
import os  # Import os to use os.path.exists
from INDU_project import load, convert_to_character, convert_to_ascii, Img, Register, save_session, reload_session

class TestLoadFunction(unittest.TestCase):
    def test_load_existing_file(self):
        # Check if the file exists before attempting to load it
        if os.path.exists("grayscale.jpg"):
            image = load("grayscale.jpg")
            self.assertIsInstance(image, Image.Image)
        else:
            self.fail("The file 'grayscale.jpg' does not exist. Make sure the file is in the same directory as the test file.")

    def test_load_non_existing_file(self):
        image = load("non_existing_image.jpg")
        self.assertIsNone(image)

class TestConvertToCharacter(unittest.TestCase):
    def test_convert_to_character(self):
        self.assertEqual(convert_to_character(0), '%')
        self.assertEqual(convert_to_character(127), 'I')
        self.assertEqual(convert_to_character(255), ' ')

class TestConvertToAscii(unittest.TestCase):
    def test_convert_to_ascii_black_pixel(self):
        image = Image.new('L', (1, 1), color=0)  # 1x1 black image
        ascii_art = convert_to_ascii(image)
        self.assertEqual(ascii_art, [['%']])

    def test_convert_to_ascii_white_pixel(self):
        image = Image.new('L', (1, 1), color=255)  # 1x1 white image
        ascii_art = convert_to_ascii(image)
        self.assertEqual(ascii_art, [[' ']])

class TestImgClass(unittest.TestCase):
    def setUp(self):
        # Check if the file exists before attempting to load it
        if os.path.exists("grayscale.jpg"):
            self.image = load("grayscale.jpg")
            self.img_instance = Img("grayscale.jpg", self.image, "test_image")
        else:
            self.fail("The file 'grayscale.jpg' does not exist. Make sure the file is in the same directory as the test file.")

    def test_set_width(self):
        # Set the target width to 100
        self.img_instance.set_width(100)
        self.assertEqual(self.img_instance.target_width, 100)
        
        # Render the ASCII art and verify that each row has 100 characters
        ascii_art = self.img_instance.render()
        for row in ascii_art:
            self.assertEqual(len(row), 100)

    def test_make_grey(self):
        grey_image = self.img_instance.make_grey()
        self.assertEqual(grey_image.mode, 'L')

    def test_render(self):
        ascii_art = self.img_instance.render()
        self.assertIsInstance(ascii_art, list)

class TestRegisterClass(unittest.TestCase):
    def setUp(self):
        # Check if the file exists before attempting to load it
        if os.path.exists("grayscale.jpg"):
            self.register = Register()
            self.image = load("grayscale.jpg")
            self.img_instance = Img("grayscale.jpg", self.image, "test_image")
        else:
            self.fail("The file 'grayscale.jpg' does not exist. Make sure the file is in the same directory as the test file.")

    def test_add_and_get_image(self):
        self.register.add_image("test_image", self.img_instance)
        retrieved_image = self.register.get_image("test_image")
        self.assertEqual(retrieved_image, self.img_instance)

    def test_remove_image(self):
        self.register.add_image("test_image", self.img_instance)
        self.register.remove_image("test_image")
        self.assertIsNone(self.register.get_image("test_image"))

class TestSessionFunctions(unittest.TestCase):
    def setUp(self):
        # Check if the file exists before attempting to load it
        if os.path.exists("grayscale.jpg"):
            self.register = Register()
            self.image = load("grayscale.jpg")
            self.img_instance = Img("grayscale.jpg", self.image, "test_image")
            self.register.add_image("test_image", self.img_instance)
            self.filename = "test_session.json"
        else:
            self.fail("The file 'grayscale.jpg' does not exist. Make sure the file is in the same directory as the test file.")

    def test_save_and_reload_session(self):
        save_session(self.filename, self.register, self.img_instance)
        new_register = Register()
        reload_session(self.filename, new_register, None)
        self.assertEqual(len(new_register.storage), 1)

    def tearDown(self):
        # Remove the temporary file if it exists
        if os.path.exists(self.filename):
            os.remove(self.filename)

if __name__ == '__main__':
    unittest.main()