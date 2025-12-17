# TASK ---> Take the code from the How To Decode A Website exercise & instead of printing the results to a screen, write the results to a txt file. 
#           In your code, just make up a name for the file you are saving to. 
#           Ask the user to specify the name of the output file that will be saved.

# METHOD 1 
#            When you open a file, it will look for it in the same directory as the Python program. 
#            If there is no file with that name, Python will create a file in that directory with the given name. 
#            To look for files in other directories, use the ../ notation to move up and down directories as necessary.
#            Every time after a .write() statement, the file will be automatically saved.
#            Opening a file for writing with 'w' will overwrite any file that currently exists with that name. 
#            If you have previously written data to that file, it is now gone as soon as Python opens it.
#            As soon as the program exists the with code block for any reason, it will close the file. 
# METHOD 2 (NOT RECOMMENDED)
#                open_file = open('file_to_save.txt', 'w')
#                open_file.write('A string to write')
#                open_file.close()
#           In the 2nd method, I created the file object by opening the file, saving the object to variable open_file, and MUST REMEMBER to manually close the file at the end of the program.
#           It's considered worse programming practice, because if there's a program error & it terminates before .close() statement, there'll be a floating open file object somewhere in memory. 

import sys 
from pathlib import Path

target_dir = Path('/Users/sheriffahmy/PythonProjects/PracticePython.org/Exercise19 - Decode A Web Page Two')
if str(target_dir) not in sys.path: 
    sys.path.append(str(target_dir))

from sherif import func

current_script_dir = Path(__file__).parent

try:
    content = func()
    user_input = input("For the content output of the 'Exercise19 - Decode a Web Page', please give me a name of the file you want to save ---> ") + ".txt"
    location_of_saved_file = current_script_dir / user_input
    with open(location_of_saved_file, 'w') as open_file:
        open_file.write(content)
except FileNotFoundError:
    print(f"Error: The file was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")