##################### TXT to HTML converter##################################
# The goal of this project was to streamline the creation of my personal website by allowing me to write articles in word, move them into a txt file readable by Python, and then converting that file into something that could be copy and pasted into an HTML page. 
# simply change the read and path file locations. Both locations should already exist and be txt files. 


################################### User Input######################################
read = "input.txt"  # the file path for the txt file you want to input
path = "output.txt" # the file path for the code's output








################################ txt 2 html converter ###############################

# If you want to control the function purely from the terminal, run this block of commented code. 

###### Copy Paste Method (old) ######

# print("Type ! to end inout. TXT: \n")

# string = [] 
# line = [] 

# while True: # multiline input
#    line = input()
#   if line == "!":
#        break
#    string.append(line)

# i = 0 # format everything in HTML
# while i < len(string):
        # print(i)
        # print(string[i])
    # if string[i] == "" :
        # string[i] = "<br>"
    # elif string[i][0:2] == "# " :
    #    string[i] = string[i].replace("# ", "")
        # string[i] = "<h1> " + string[i] +" </h1>"
    # elif string[i][0:2] == "##" :
        # string[i] = string[i].replace("##", "")
        # string[i] = "<h2> " + string[i] +" </h2>"
    # else :
        # string[i] = "<p> " + string[i] + " </p>"
    #print(string[i])
    # i = i + 1
        

 # fullText = "</p> \n\n<p>".join(string) # make the immutable string

 # print("Your file reads: \n" , fullText, sep = "")# print it out
# this method will create an extra "<p></p>" pair at the beginning and end of the code.       
###################################


try: # opens the file we want to use as input
    with open(read, "r") as file:
        content = file.read()
        # print(content)
except FileNotFoundError:
    print("file not found")
except PermissionError:
    print("You don't have permission to open this file")


i = 0

string = content.split("\n") # breaks up the content of the 

# print(string)

while i < len(string):
        # print(i)
        # print(string[i])
    if string[i] == "" :
        string[i] = "<br>"
    elif string[i][0:2] == "# " :
        string[i] = string[i].replace("# ", "")
        string[i] = "<h1> " + string[i] +" </h1>"
    elif string[i][0:2] == "##" :
        string[i] = string[i].replace("##", "")
        string[i] = "<h2> " + string[i] +" </h2>"
    else :
        string[i] = "<p> " + string[i] + " </p>"
    # print(string[i])
    i = i + 1




fullText = "\n\n".join(string)




# Send code to new file

with open(path, "w") as file:
    file.write(fullText)
    print(f"txt file '{path}' was created")
    




