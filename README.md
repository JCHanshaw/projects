# Projects
This is a collection of coding projects I've made I'm proud of.

## Python Games
I've coded a couple of common games in Python. They represent my first forray in the world of Python coding.
### Tick Tac Toe

I made this code as a part of an online course to study for the Python PCEP exam. I learned a lot from the course, and would highly recommend it. The course can be found at OpenEDG under the name "Python Essentials 1 | PCEP-30-02 Ready \[English]." 

The code itself is a playable game of Tick Tac Toe. This project taught me a lot about building functions in Python, as it utilizes them frequently. The function in charge of checking to see if a player had won and the function in charge of playing the computer's moves were the hardest to code. Currently, the computer opponent plays moves at random, and is something I would like to update at a future date. 


### Chess 
Another game I coded in Python. This one is still very much a work in progress but I like what I've accomplished so far. WORK IN PROGRESS

## Swinging Pendulum 
This is one of the most complicated pieces of code I've made. This was completed as a part of a school project, and uses MATLAB. It accomplished two things. 

First, it simulates the motion of an inverted pendulum. This inverted pendulum is a long rod connected to a wheeled-cart that can move freely along the x axis. It accounts for the momentum of both the cart and the rod, and using a ODE45 differential equation solver to find its motion.

Second, it simulates a PID controler that has been set up specifically to move the cart such that the rod stays balanced in the up-right position. The P, I, and D gain can all be changed in the User_Input file. 

The code creates graphs of the carts position, the rod's angular position, and creates a animation of the inverted pendulum's movement. 

To run it, you need to have all the files in the Swinging Pendulum folder downloaded. You must then run the User_Input.m file. 

## Website Building
I decided to teach myself HTML so that I could build my own website to show off some of the projects I have worked on. However, typing out long paragraphs in HTML was tedious, and I prefer writing in Microsoft Word. To solve this problem, I made a Python script that reads an input txt file, puts it in HTML format, and creates a txt output file. This allows me to write and edit in Word, and then I can copy the relevant text into a txt document and run the script. I can then copy the output document into my website's repository. 

Right now, the code mostly just wraps paragraphs in HTML's paragraph elements. It can also wrap lines in header elements, if you begin the line with hashtags, using Markdown formatting. I would like to eventually improve the code to the point it can create entire HTML files straight from word. For this function to be useful, however, it would have to be able to handle image processing and embeds. I hope to add this functionality in the future. 
