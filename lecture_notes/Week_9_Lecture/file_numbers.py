#With allows us to use open() and then with will close it file once open is done
#open will fine the file pi_number.txt adn will take its content and turn it ino an object that it stores inside of file_object

file_path = '/home/whateveruser/other_file/text_files/filename.txt'

with open('pi_number.txt') as file_object:
    contents = file_object.read() 
    print(contents)
    print(contents.rstrip())