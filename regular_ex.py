#Regular expressions

#Goal: To find patterns inside of text
#Exampple: If you're running a website you may want to make sure
#that E-mail addresses and phone numbers entered by the users are valid

#Write a function to validate the format of a phone number passed as a 
#string parameter

def validate_phone_number(pn):
    '''
    Purpose: To make sure the phone # passed takes the format of
    area code (3 numbers) - prefix (3 numbers) - 4 numbers
    
    Parameter: pn - the phone number to whose format we want to check; str
    
    Return Value: True or False depending on if pn has the valid format; bool
    '''

    #Rejects anything that isn't length of 12
    if len(pn) != 12: 
        return False

    #Makes sure thay the dashes are in the correct place
    if pn[3] != '-' or pn[7] != '-':
        return False

    #Check to see if the area code, prefix and last four are numbers
    for i in range(0,3):
        if not pn[i].isdigit():
            return False

    

if __name__ == "__main__":
    pass