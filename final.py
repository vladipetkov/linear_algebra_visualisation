from tkinter import *
import numpy as np

root = Tk()
root.title("Черен Петър") #the title is an old bulgarian card game for children. I chose it, because the girl, that I chose to draw is a character of this game
root.geometry("1000x800")

canvas = Canvas(root, bg = '#B6D0E2')
canvas.pack(fill="both", expand=True)

"""
I apologise in advance, because instead of writing matrices 
as [[x1, x2], 
    [y1, y2]] 
I have written them 
as [[x1, y1], 
    [x2, y2]]
So technically, from this point of view, I have worked with tansposed matrices in the whole homework.
Even though I did this unintentionally, I think that this way it is actually easier to read or at least it is for me.
Also, I'm sorry for the too many comments :)
"""

#BASIC MATRICES

#basic matrix helps working with the ovals, while secondary matrix I use with the function create_polygon;
#I have to create two matrices because create_oval uses only two points and if I give secondary matrix to create_oval, it won't work; vice versa - basic matrix won't create anything when passed to create_polygon

basic_matrix = np.array([[400,80],   #we need a matrix which we can multiply with another matrix in order to receive a third matrix, which will be the coordinates of the oval we want to create (more explanations later);
                         [600,290]]) #the hair of the girl is basic_matrix
secondary_matrix = [[483, 137],
                               [496, 152],
                               [500, 164],
                               [497, 176],
                               [509, 178],
                               [501, 146], #this matrix helps me create different parts of the body and the surroundings;
                               [493, 140]] #the initial matrix draws the nose of the character

#FUNCTIONS

# because an array cannot be passed to any of the drawing functions of tkinter, we need a function that converts an array into a list, so we can give the list to the create_oval and create_polygon functions and it will automatically draw the shape, using the points in the converted_matrix
def list_convertion(matrix):
    converted_matrix = [] 
    for i in range(len(matrix)): #we tell python to go through all of the elements in the original matrix
        converted_row=[]
        for j in range(len(matrix[i])): #here it goes through the sublists and adds each element of the sublist into the converted_row list
            converted_row.append(matrix[i][j])
        converted_matrix.append(converted_row) #here we append the converted_row into the converted matrix
    return converted_matrix #and I want it to return the matrix so I can use it afterwards

#OVAL functions
def drawing_new_oval(w, x, y, z, color, *optionalargs):
    #here we define a function that draws an oval when we provide the coordinates that create_oval uses as starting and ending point
    #if you are wondering how do I know the coordinates of the starting and ending point that I will provide to create_oval, I use a function which is at the end of the code. It determines the exact position for each element when activated
    #explanation about *optionalargs is at the end of the function
    """"
    let's say that we want to multiply the following matrices:
    basic_matrix = [[400,80],
                    [600,290]])
    and
    helping_matrix = [[a,b],[c,d]].
    After we multiply helping_matrix with basic_matrix, we receive a third matrix which looks like that:
    new_figure_matrix = [[400a + 600b, 80a + 290b],
                         [400c + 600d, 80c + 290d]]
    now if we want each of these elements of the matrix to be equal to a specific coordinate, we can make the following system:
    |400a + 600b = w
    |80a + 290b = x
    |400c + 600d = y
    |80c + 290d = z
    and when we substitude each of w, x, y, z and solve the system of equations, we receive the values for a, b, c, d respectfully
    which are the values of the helping matrix.
    So basically I tell python to mutiply the basic matrix with such a matrix,
    that I receive a new one with the coordinates of the points that I want to create an oval around.
    """
    helping_matrix = []

    #to create a system of equations we have to use np.linalg.solve() which takes two matrices: one being the coefficients in front of the variables (which has to be square matrix), and the other being the values that are after the equal sign (in other words the outcome)
    A = np.array([[400, 600], 
                  [80, 290]]) #this is technically new_figure_matrix
    B = np.array([w, x])
    C = np.array([y, z])

    #since the np.linalg.solve does not let us to regulate the unknown variables and takes the first coefficients of each sublist as coef. of the same variable, we have to separate the system above in two parts 
    #and since the coefficients of a and c, and b and d are the same we can use one matrix (A) as first matrix and only change the outcome (matrices B and C)
    D = np.linalg.solve(A, B) #from here we receive the values of a and b
    E = np.linalg.solve(A, C) #from here we receive the values of c and d

    helping_matrix = [[D[0], D[1]], [E[0], E[1]]] #here I add the values of a, b, c and d to helping_matrix manually because it's easier
    
    #now we have to create a function that calculates the new figure matrix (by multiplying basic_matrix and helping_matrix) and draws it
    def calculate_and_draw(helping_matrix, color):
        new_figure_matrix = np.matmul(helping_matrix, basic_matrix)
        new_figure_matrix = list_convertion(new_figure_matrix)
        canvas.create_oval(new_figure_matrix, fill= color, outline = "")

    #Optional arguments and initialising of calculate_and_draw
    """
    My initial idea was to only create the game character, however later I also decided to create the surrounding,
    which includes the ship, the boat's wheel, fence, sun, clouds, etc.
    I wanted to make the inside of the boat's wheel transperent so it can be as close to a real one as possible and let us see behind it. 
    This however required me to draw with the outline of the oval and not the inside of it as I have 
    done with every other oval in this program and therefore made me think how to make some small changes 
    that will regard only one wheel. 
    Because I have to use matrix multiplication I cannot simply use create_oval function straight, so I had to make changes to this main function.
    I decided to give this function optional parameters which will be basically the width of the outline and its color.
    These values will be stored in a list made specifically for optional variables.
    If the list is empty, the calculate_and_draw function is triggered and creates an oval.
    If there are optional variables passed to the main function, they are stored in the list.
    If the list has at least one variable, the same actions as in calculate_and_draw function are executed,
    but the optional args are also being passed to the create_oval function.
    """
    optionalargs_list = []
    for arguement in optionalargs:
        optionalargs_list.append(arguement)

    if not optionalargs_list: #this statement for my surpise means "if the list is empty:"
        calculate_and_draw(helping_matrix, color)
    else:
        new_figure_matrix = np.matmul(helping_matrix, basic_matrix)
        new_figure_matrix = list_convertion(new_figure_matrix)
        canvas.create_oval(new_figure_matrix, fill = color, width = optionalargs_list[0], outline = optionalargs_list[1])

def reflecting_an_oval(w, x, y, z, color): 
    #this function takes the points of a matrix that we want to reflect and returns the reflected matrix 
    #this is because I pass coordinates to the draw_new_oval function which stores them into a matrix somewhere inside of python's memory, to which I don't really have access. This is why I don't pass a matrix instead of the coordiates
    """"
    when we reflect a point using the reflection_matrix, we receive the same poistion of the point (the same x and y), 
    however on the other side of the x-axis (which is 3rd quadrant, since we are in 4th), which in our case is somewhere far from the canvas, that we cannot see.
    Because I want to reflect based on the x,
    when we add the x of the line, that we reflect around, to the result of the multiplication of both matrices, we receive a small positive number,
    which represents the number of positions/scalars difference between the point, that we reflect, and the line that, we reflect around.
    When we add the x of the line again we receive the number of positions between the point and the line, however after the line, 
    which basically means that we have received the reflected point relative to the line, that we reflect around.
    """
    reflection_matrix = np.array([[-1,0],
                                  [0,1]]) 

    matrix_that_we_want_to_reflect = np.array([[w, x], 
                                               [y, z]])
    
    reflected_matrix = np.matmul(matrix_that_we_want_to_reflect, reflection_matrix)
    reflected_matrix = list_convertion(reflected_matrix)
    reflected_matrix[0][0] += 2*503.5 #I only reflect ovals around line x=503.5
    reflected_matrix[1][0] += 2*503.5
    canvas.create_oval(reflected_matrix, fill= color, outline = "")


#POLYGON functions
def drawing_new_polygon(matrix, degree, scalar, moving_x, moving_y, reflecting_x, reflecting_y, color, *functions): 
    """"
    I wanted to create a function that draws and calculates everything for me, with the minimal interactions from me.
    This function takes a matrix (it would always be secondary_matrix, because we want to work with it,
    however I don't assign it as default value, because of the presense of optional variables(*functions),
    which would complicate things a lot).
    The other variables which the function takes are the different components that each function needs to do its job, 
    so we have degree, which will be passed to the reflecting function (if the function is present), scalar, which is passed
    to the sizing function (if the function is present), moving_x and moving_y, which are passed to the moving function, reflecting_x and reflecting_y,
    which are passed to the reflecting function, color, which is passed to the create_polygon function and optional functions, which will trigger them
    if present and will calculate the changes in the matrix that I want to draw.
    Note that if for example rotating function is not present I still have to give a value for the degree variable, however it won't be used, so 
    it can be absolutely anything, but still has to be present in order for everything to function fine.
    """

    for function in functions: # this loop checks through all of the present optional functions to determine which ones are present and have to be triggered
        if function == rotating_a_polygon:
            matrix = rotating_a_polygon(matrix, degree) #if present, the rotating_a_polygon function is triggered and because of the return statement at the end of the rotating_a_polygon function the rotated matrix's value is being passed to the matrix here and we receive a rotated matrix
        elif function == sizing_a_polygon:
            matrix = sizing_a_polygon(matrix, scalar) #afterwards each of the next elif statements is checked and if true - executed; they also alter the matrix so at the end I receive the figure I want to draw
        elif function == moving_a_polygon:
            matrix = moving_a_polygon(matrix, moving_x, moving_y)
        elif function == reflecting_a_polygon_by_x:
            matrix = reflecting_a_polygon_by_x(matrix, reflecting_x) 
        elif function == reflecting_a_polygon_by_y:
            matrix = reflecting_a_polygon_by_y(matrix, reflecting_y)
        
    canvas.create_polygon(matrix, fill= color, outline = "") #the end version of the matrix is being drawn here
    return matrix #this statement is excessive now, however when drawing I used to put print() around the element I was drawing to see the initial position. Shortly it helped me locate the position of the figure if it was outside of the visible screen.

# here each of the functions that can be passed to drawing_new_polygon function are being defined
def reflecting_a_polygon_by_x(matrix, reflecting_x): 
    """
    This and the following reflecting functions work exactly the same as the reflecting_an_oval function,
    however because I input a matrix here (I pass a matrix to the drawing_new_polygon function), 
    I can forward it to that function instead of inputting the coordinates one by one, while in the reflecting_an_oval
    I couldn't pass a matrix because I didn't have a matrix with the coordinates that I want to reflect (because the calculations are 
    done by python; I believe I've discussed this a bit up in the code as well).
    I also want to mirror the polygons around certain lines, unlike the ovals which I needed to reflect around a line that goes through the middle of the face,
    so I have another variable here and it is exactly the line that I want to reflect around (reflecting_x)
    """
    reflection_matrix = np.array([[-1,0],
                                  [0,1]])
    reflected_matrix = np.matmul(matrix, reflection_matrix)
    reflected_matrix = list_convertion(reflected_matrix)

    for i in range(len(reflected_matrix)): 
        reflected_matrix[i][0] += 2*reflecting_x #I want to add the distance to only the first elements in each sublist, so there is only change in the x and not in the y

    return reflected_matrix

def reflecting_a_polygon_by_y(matrix, reflecting_y): #same function as the previous one, but for y
    reflection_matrix = np.array([[1,0],
                                  [0,-1]])
    reflected_matrix = np.matmul(matrix, reflection_matrix)
    reflected_matrix = list_convertion(reflected_matrix)

    for i in range(len(reflected_matrix)): 
        reflected_matrix[i][1] += 2*reflecting_y 

    return reflected_matrix

def rotating_a_polygon(matrix, degree):
    rotation_matrix = np.array([[np.cos(np.radians(degree)), np.sin(np.radians(degree))],
                                [-np.sin(np.radians(degree)), np.cos(np.radians(degree))]]) #since I am working with transposed matrices, the original rotation matrix (which has -sin in the upper right corner) has to be trasposed to be counter-clockwise 
    
    M1x = matrix[0][0] #I assign the x and y to M1x and M1y because here the initial values will be stored in these arguments and if I use matrix[0][0] and matrix[0][1] instead of M1x and M1y somewhere further I will receive completely different values from the beginning ones (speaking from experience :'))
    M1y = matrix[0][1]
    
    for i in range(len(matrix)): 
        matrix[i][0] -= M1x #I have to substract the x of the first point from the x of every point so I can move the matrix to the begginning of the coordinate system where I can rotate around the beginning point (0, 0)
        matrix[i][1] -= M1y #I do the same for the y's

    rotated_matrix = np.matmul(matrix, rotation_matrix)
    rotated_matrix = list_convertion(rotated_matrix)

    for i in range(len(rotated_matrix)): 
        rotated_matrix[i][0] += M1x #here I add the x and y's of the first point so I can bring the figure to the original position
        rotated_matrix[i][1] += M1y

    for i in range(len(matrix)): 
        matrix[i][0] += M1x #I have to undo what I did in lines 217 - 219, so the original matrix stays unchanged and works properly for other altering funtions as well
        matrix[i][1] += M1y
    
    return rotated_matrix

def sizing_a_polygon(matrix, scalar):
    sizing_matrix = np.array([[scalar,0],
                              [0,scalar]]) #the main diagonal of the matrix has to be "scalar" so each x and y are multiplied with the same number and the figure is sized up or down
    
    sized_matrix = np.matmul(matrix, sizing_matrix)
    sized_matrix = list_convertion(sized_matrix)

    return sized_matrix

def moving_a_polygon(matrix, moving_x, moving_y):
    moving_matrix = np.array([[1, 0, 0],
                              [0, 1, 0],
                              [moving_x, moving_y, 1]]) #since I am working with transposed matrices, again the place of x and y have to be switched from the traditional matrix for moving 
    
    for i in range(len(matrix)):
        matrix[i].append(1) # because my secondary_matrix has size 7x2 and the moving matrix is 3x3 I have to add one more column to the secondary_matrix
   
    moved_matrix = np.matmul (matrix, moving_matrix)
    moved_matrix = list_convertion(moved_matrix)

    for i in range(len(moved_matrix)):
        del moved_matrix[i][2] #after the multiplication is done and I have received the altered matrix and can delete the third column, which consists of 1s
    
    return moved_matrix


# ELEMENT DRAWING
drawing_new_oval(51, 28, 123, 100, "#E1C16E") #sun
drawing_new_oval(715, 24, 804, 96, "#E5E4E2") #cloud
drawing_new_oval(783, 13, 846, 72, "#E5E4E2") #cloud
drawing_new_oval(850, 75, 918, 120, "#E5E4E2") #cloud
drawing_new_oval(836, 37, 890, 83, "#E5E4E2") #cloud
drawing_new_oval(673, 55, 770, 140, "#E5E4E2") #cloud
drawing_new_oval(720, 54, 850, 160, "#E5E4E2") #cloud
drawing_new_oval(809, 54, 887, 140, "#E5E4E2") #cloud
drawing_new_oval(822, 92, 887, 151, "#D3D3D3") #second cloud
drawing_new_oval(866, 110, 953, 175, "#D3D3D3") #second cloud
drawing_new_oval(792, 122, 890, 205, "#D3D3D3") #second cloud
drawing_new_oval(836, 160, 921, 209, "#D3D3D3") #second cloud
drawing_new_oval(940, 128, 1000, 172, "#D3D3D3") #second cloud
drawing_new_oval(890, 150, 990, 210, "#D3D3D3") #second cloud
drawing_new_oval(978, 145, 1020, 190, "#D3D3D3") #second cloud
drawing_new_oval(50, 181, 120, 218, "#E5E4E2") #third cloud
drawing_new_oval(99, 174, 135, 207, "#E5E4E2") #third cloud
drawing_new_oval(126, 189, 157, 207, "#E5E4E2") #third cloud
drawing_new_oval(62, 202, 95, 228, "#E5E4E2") #third cloud
drawing_new_oval(82, 203, 122, 234, "#E5E4E2") #third cloud
drawing_new_oval(102, 196, 150, 230, "#E5E4E2") #third cloud
drawing_new_oval(107, 214, 170, 268, "#D3D3D3") #forth cloud
drawing_new_oval(134, 204, 185, 257, "#D3D3D3") #forth cloud
drawing_new_oval(156, 219, 207, 257, "#D3D3D3") #forth cloud
drawing_new_oval(92, 232, 145, 278, "#D3D3D3") #forth cloud
drawing_new_oval(112, 233, 172, 284, "#D3D3D3") #forth cloud
drawing_new_oval(132, 226, 200, 280, "#D3D3D3") #forth cloud
drawing_new_polygon(secondary_matrix, 300, 0.8, -240, -70, 178, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #seagul
drawing_new_polygon(secondary_matrix, 300, 0.8, -240, -70, 178, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #seagul
drawing_new_polygon(secondary_matrix, 300, 0.8, -170, -20, 178, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #seagul
drawing_new_polygon(secondary_matrix, 300, 0.8, -170, -20, 249, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #seagul
drawing_new_polygon(secondary_matrix, 300, 0.8, -240, 20, 178, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #seagul
drawing_new_polygon(secondary_matrix, 300, 0.8, -240, 20, 178, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #seagul
drawing_new_polygon(secondary_matrix, 300, 1.3, 50, 20, 731, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #seagul
drawing_new_polygon(secondary_matrix, 300, 1.3, 50, 20, 731, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #seagul
drawing_new_polygon(secondary_matrix, 300, 1.3, 150, 80, 831, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #seagul
drawing_new_polygon(secondary_matrix, 300, 1.3, 150, 80, 831, 0, "#51414F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #seagul


drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1600, 0, 0, "#9EAFBB", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #fence
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1600, 518, 0, "#9EAFBB", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #fence
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1580, 0, 0, "#B6D0E2", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #air
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1580, 518, 0, "#B6D0E2", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #air
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1540, 0, 0, "#9EAFBB", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #fence
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1540, 518, 0, "#9EAFBB", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #fence
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1520, 0, 0, "#B6D0E2", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #air
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1520, 518, 0, "#B6D0E2", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #air
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1480, 0, 0, "#9EAFBB", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #fence
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1480, 518, 0, "#9EAFBB", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #fence
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1460, 0, 0, "#B6D0E2", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #air
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1460, 518, 0, "#B6D0E2", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #air
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1420, 0, 0, "#9EAFBB", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #fence
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1420, 518, 0, "#9EAFBB", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #fence
drawing_new_oval(509, 476, 538, 506, "#36454F") #floor
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1400, 0, 0, "#B6D0E2", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #air
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1400, 518, 0, "#B6D0E2", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #air
drawing_new_oval(509, 299, 529, 800, "#8393A5") #pole
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1300, 0, 0, "#36454F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #floor
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1300, 518, 0, "#36454F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #floor
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1360, 0, 0, "#36454F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #floor
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1360, 518, 0, "#36454F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #floor
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1260, 0, 0, "#36454F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #floor
drawing_new_polygon(secondary_matrix, 270, 17, -8390, -1260, 518, 0, "#36454F", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #floor
drawing_new_oval(512, 528, 525, 542, "#36454F") #floor
drawing_new_oval(507, 533, 550, 608, "#36454F") #floor
drawing_new_oval(411, 581, 642, 800, "#36454F") #floor


drawing_new_polygon(secondary_matrix, 287, 1.6, -240, -102, 0, 0, "#6082B6", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #lower hat ribbon
drawing_new_polygon(secondary_matrix, 279, 1.6, -238, -104, 0, 0, "#A8BFD7", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #upper hat ribbon
drawing_new_oval(400, 80, 600, 290, "#4E342E") #hair
drawing_new_oval(485, 205, 521, 256, "#D2BBA7") #neck
drawing_new_oval(441, 109, 566, 230, "#EBD5BD") #face 
drawing_new_oval(455, 170, 480, 180, "#E3A1AE") #blush
reflecting_an_oval(455, 170, 480, 180, "#E3A1AE") #counter-blush
drawing_new_oval(467, 147.6, 477.6, 156, "#000000") #eye
reflecting_an_oval(467, 147.6, 477.6, 156, "#000000") #counter-eye
drawing_new_oval(460, 147, 484, 152, "#000000") #eyeline
reflecting_an_oval(460, 147, 484, 152, "#000000") #counter-eyeline
drawing_new_oval(485, 197, 522, 205.8, "#CD5C5C") #lower lip
drawing_new_oval(481, 196, 505, 204, "#CD5C5C") #upper left lip
reflecting_an_oval(481, 196, 505, 204, "#CD5C5C") #upper right lip
drawing_new_oval(493, 213, 514, 216, "#D2B48C") #chin
drawing_new_polygon(secondary_matrix, 0, 0, 0, 0, 0, 0, "#DCC4A8") #nose
drawing_new_oval(460, 137, 488, 141, "#4E342E") #eyebrow
reflecting_an_oval(460, 137, 488, 141, "#4E342E") #eyebrow

drawing_new_oval(442, 78, 560, 115, "#B0C4DE") #lower part of the hat
drawing_new_oval(439, 68, 565, 107, "#4682B4") #upper part of the hat

drawing_new_oval(390, 130, 441, 142, "#D2BBA7") #left hand
drawing_new_oval(393, 133, 442, 144, "#ECD1BD") #left hand upper layer
drawing_new_oval(603, 425, 617, 465, "#D2BBA7") #right hand
drawing_new_oval(605, 427, 620, 467, "#ECD1BD") #right hand upper layer

drawing_new_polygon(secondary_matrix, 11, 3, -923, -18, 0, 0, "#497499", rotating_a_polygon, sizing_a_polygon, moving_a_polygon) #right jeans pocket
drawing_new_polygon(secondary_matrix, 11, 3, -930, -18, 0, 0, "#4682B4", rotating_a_polygon, sizing_a_polygon, moving_a_polygon) #right jeans pocket
drawing_new_polygon(secondary_matrix, 11, 3, -923, -18, 508, 0, "#497499", rotating_a_polygon, sizing_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #left jeans pocket
drawing_new_polygon(secondary_matrix, 11, 3, -930, -18, 508, 0, "#4682B4", rotating_a_polygon, sizing_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #left jeans pocket
drawing_new_polygon(secondary_matrix, 356, 2.7, -880, -300, 509, 400, "black", rotating_a_polygon, sizing_a_polygon, moving_a_polygon, reflecting_a_polygon_by_y, reflecting_a_polygon_by_x) #left foot
drawing_new_polygon(secondary_matrix, 0, 2.7, -880, -300, 477, 400, "black", rotating_a_polygon, sizing_a_polygon, moving_a_polygon, reflecting_a_polygon_by_y) #right foot
drawing_new_oval(456, 587, 569, 684, "#36454F") #floor
drawing_new_polygon(secondary_matrix, 11, 7.4, -3116, -635, 0, 0, "#4682B4", rotating_a_polygon, sizing_a_polygon, moving_a_polygon) #right leg
drawing_new_polygon(secondary_matrix, 11, 7.4, -3116, -635, 508, 0, "#4682B4", rotating_a_polygon, sizing_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #feft leg

drawing_new_polygon(secondary_matrix, 215, 3.7, -1407, -208, 0, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #left arm
drawing_new_polygon(secondary_matrix, 284, 3.2, -1050, -149, 503.5, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #left shoulder
drawing_new_polygon(secondary_matrix, 270, 3.2, -1198, -149, 0, 267, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_y) #left armpit
drawing_new_polygon(secondary_matrix, 310, 3.8, -1467, -238, 0, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #shirt
drawing_new_polygon(secondary_matrix, 323, 4, -1560, -260, 0, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #shirt
drawing_new_polygon(secondary_matrix, 8, 3.9, -1476, -264, 200, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #shirt torso

drawing_new_polygon(secondary_matrix, 284, 3.2, -1777, -149, 200, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #right shoulder
drawing_new_polygon(secondary_matrix, 283, 3, -1060, -80, 503, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #right armpit
drawing_new_polygon(secondary_matrix, 265, 3, -1090, -75, 503, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #right shoulder filler
drawing_new_polygon(secondary_matrix, 23, 3.9, -1287, -267, 0, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #right arm
drawing_new_polygon(secondary_matrix, 8, 3.9, -1476, -264, 508, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #shirt torso
drawing_new_polygon(secondary_matrix, 8, 3.9, -1454, -257, 508, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #shirt torso
drawing_new_polygon(secondary_matrix, 8, 3.9, -1454, -257, 508, 0, "#E6E6FA", sizing_a_polygon, rotating_a_polygon, moving_a_polygon) #shirt torso
drawing_new_oval(586.6, 285, 634, 325, "#E6E6FA") #shirt( filling)
drawing_new_oval(611, 316, 622, 330, "#E6E6FA") #shirt( filling)
drawing_new_oval(497, 250, 579, 310, "#E6E6FA") #shirt( filling)
drawing_new_oval(560, 250, 590, 279, "#E6E6FA") #shirt (filling)
drawing_new_oval(450, 272, 552, 364, "#E6E6FA") #shirt (filling)
drawing_new_oval(463, 338, 554, 418, "#E6E6FA") #shirt (filling)
drawing_new_oval(487, 410, 516, 447, "#E6E6FA") #shirt (filling)
drawing_new_oval(498.5, 310, 508.5, 320, "#F4C430") #shirt button 1
drawing_new_oval(498.5, 350, 508.5, 360, "#F4C430") #shirt button 2
drawing_new_oval(498.5, 390, 508.5, 400, "#F4C430") #shirt button 3
drawing_new_oval(600, 422, 608, 430, "#F4C430") #shirt button 1
drawing_new_oval(402, 148, 410, 156, "#F4C430") #shirt button 1
drawing_new_oval(565, 240, 590, 245, "#F4C430") #epaulette
drawing_new_oval(416, 240, 441, 245, "#F4C430") #epaulette
drawing_new_polygon(secondary_matrix, 330, 1.9, -470, -20, 0, 0, "#4682B4", rotating_a_polygon, sizing_a_polygon, moving_a_polygon) #scarf
drawing_new_polygon(secondary_matrix, 330, 1.9, -470, -20, 503.5, 0, "#4682B4", rotating_a_polygon, sizing_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #scarf


drawing_new_oval(170, 335, 407, 572, "", 30, "#5F3712") #outer wheel
drawing_new_oval(238.5, 403.5, 338.5, 503.5, "#5F3712") #barrel
drawing_new_oval(131, 443.5, 446, 463.5, "#5F3712") #side handles
drawing_new_oval(278.5, 301, 298.5, 606, "#5F3712") #upper and lower handles
drawing_new_oval(268.5, 433.5, 308.5, 473.5, "#734E3D") #spindle
drawing_new_polygon(secondary_matrix, 358, 6.5, -2460, -460, 503.5, 0, "#6B5E54", sizing_a_polygon, rotating_a_polygon, moving_a_polygon, reflecting_a_polygon_by_x) #wheel platform


#this is the function, which checks what the coordinates of the starting and ending point that I will provide to create_oval are
#Using my most favorite feature in tkinter - binding, I can click everywhere on the screen and it will print the coordinates of the clicked point
def checking_x_y_of_a_point(event):
    print(f"The coordinates of the clicked point are: x - {event.x}, y - {event.y}")
canvas.bind("<Button>", checking_x_y_of_a_point) 

root.mainloop()