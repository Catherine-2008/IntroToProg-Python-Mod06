# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions, classes, and SoC
# Change Log: (Who, When, What)
#   CatherineJ, 11/17/2025, Created Script
# ------------------------------------------------------------------------------------------ #

import json
import _io

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.

class IO:
    """
    A collection of presentation layer functions that manage user input
            and output
    Change Log: (Who, When, What)
        CatherineJ, 11/17/2025, Created Class
        CatherineJ, 11/17/2025, Added the output_message function
        CatherineJ, 11/17/2025, Added the output_menu function
        CatherineJ, 11/17/2025, Added the input_menu_choice function
        CatherineJ, 11/17/2025, Added the output_student_courses function
        CatherineJ, 11/17/2025, Added the input_student_data function
    """
    @staticmethod
    def output_message(message: str, error: Exception =None):
        """
        This function displays messages to the user
        Change Log: (Who, When, What)
            CatherineJ, 11/17/2025, Created Function
        :param message: The message to display
        :param error: The error to display, which is optional
        :return: None
        """
        print(message)
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error.__doc__)
            print(error.__str__())

    @staticmethod
    def output_menu(menu):
        """
        This function displays the menu options to the user
        Change Log: (Who, When, What)
            CatherineJ, 11/17/2025, Created function
        :param menu: The memu to display
        :return: None
        """
        IO.output_message(menu)

    @staticmethod
    def input_menu_choice():
        """
        This function gets the user's menu choice
        Change Log: (Who, When, What)
            CatherineJ, 11/17/2025, Created Function
        :return choice: The user's choice
        """
        choice: str = ""
        choice = input("What would you like to do: ")
        while choice not in ['1','2','3','4']:
            IO.output_message("Please choose an option within ['1','2','3','4']")
            choice = input("What would you like to do: ")
        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """
        This function creates and displays a custom message
        Change Log: (Who, When, What)
            CatherineJ, 11/17/2025, Created Function
        :param student_data: The table of student data
        :return: None
        """
        print("-" * 50)
        for student in student_data:
            IO.output_message(f'Student {student["FirstName"]} {student["LastName"]}'
                              f' is enrolled in {student["CourseName"]}')
        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):
        """
        This function gets the new student data from the user
        Change Log: (Who, When, What)
            CatherineJ, 11/17/2025, Created Function
        :param student_data: The table with the current student data
        :return student_data: The table appended with the newly entered student data
        """
        student_first_name: str = ''  # Holds the first name of a student entered by the user.
        student_last_name: str = ''  # Holds the last name of a student entered by the user.
        course_name: str = ''  # Holds the name of a course entered by the user.
        student_dict: dict = {}  # Data of one student

        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            course_name = input("Please enter the name of the course: ")
            student_dict = {"FirstName": student_first_name,
                            "LastName": student_last_name,
                            "CourseName": course_name}
            student_data.append(student_dict)
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")
        except ValueError as e:
            IO.output_message(str(e), e)
        except Exception as e:
            IO.output_message("Error: There was a problem with your entered data.", e)
        return student_data

class FileProcessor:
    """
    A collection of processing layer functions that work with JSON files
    Change Log: (Who, When, What)
        CatherineJ, 11/17/2025, Created Class
        CatherineJ, 11/17/2025, Added the read_data_from_file function
        CatherineJ, 11/17/2025, Added the write_data_to_file function
    """
    @staticmethod
    def read_data_from_file(file_name: str):
        """
        This function reads the data from the JSON file
        Change log: (Who, When, What)
            CatherineJ, 11/17/2025, Created Function
        :param file_name: The name of the JSON file
        :return student_data: The table with the retrieved data from the JSON file
        """
        student_data: list = []
        file_obj = _io.TextIOWrapper # Holds a reference to an opened file.
        try:
            file_obj = open(file_name, "r")
            student_data = json.load(file_obj)
            file_obj.close()
        except Exception as e:
            IO.output_message("Error: There was a problem with reading the file.")
            IO.output_message("Please check that the file exists and that it is in a json format.", e)
        finally:
            if not file_obj.closed:
                file_obj.close()
        return student_data

    @staticmethod
    def write_data_to_file(student_data: list, file_name:str):
        """
        This function writes the data to the JSON file
        Change Log: (Who, When, What)
            CatherineJ, 11/17/2025, Created Function
        :param student_data: The table with the student's data
        :param file_name: The name of the JSON file
        :return: None
        """
        file_obj = _io.TextIOWrapper
        try:
            file_obj = open(file_name, "w")
            json.dump(student_data, file_obj, indent=4)
            file_obj.close()
            IO.output_message("The following data was saved to file!")
            for student in student_data:
                IO.output_message(f'Student {student["FirstName"]} '
                      f'{student["LastName"]} is enrolled in {student["CourseName"]}')
        except Exception as e:
            if not file_obj.closed:
                file_obj.close()
            IO.output_message("Error: There was a problem with writing to the file.")
            IO.output_message("Please check that the file is not open by another program.",e)


# When the program starts, read the file data into a list of lists (table)
students=FileProcessor.read_data_from_file(FILE_NAME)

# Present and Process the data
while True:

    # Present the menu of choices
    IO.output_menu(MENU)
    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":
        students=IO.input_student_data(student_data=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_courses(student_data=students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(student_data=students, file_name= FILE_NAME)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

print("Program Ended")
