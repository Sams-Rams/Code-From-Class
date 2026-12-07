def movie_data(filename):
    '''
    Purpose: To process a file and return a list of lists containing the
    two-dimensional data from the file.
    
    Parameters: The file is in csv (comma separated values) format, there is 
    only one header row and the data begins directly after.
    
    Return Value: A list of lists containing the relational data
    '''
    #A big list
    holiday_movies = []

    movie_file = open(filename, 'r')

    movie_file.readline() #skips the header row in the file

    for line in movie_file:         #A line from the file as a string
        line = line.strip().split(',')  #The line is now a list

        for i in range(1,5):
            line[i] = float(line[i])

        line[3] = int(line[3])

        for i in range(6,8):
            line[i] = float(line[i])

        holiday_movies.append(line)

    movie_file.close()

    return holiday_movies

if __name__ == "__main__":
    file = "holiday_movie_sales.csv"
    holiday_movie_data = movie_data(file)
    print(movie_data)

    #If I want to print the third row
    #print(holiday_movie_data[2])

    #If I want to print the #1 movie of the holiday from the 3rd row
    #print(holiday_movie_data[2][5])

    #If I want to print the #1 movie from the Halloween holiday
    #for row in holiday_movie_data:
        #if row[0] == "Halloween":
            #print(row[5])

    #If we we want to sum the total gross for Labor Day and Labor Day Weekend
    #movie_gross = 0

    #for row in holiday_movie_data:
        #if row[0] == "Labor Day" or row[0] == "Labor Day Weekend":
            #movie_gross += row[6]

    #print(movie_gross)