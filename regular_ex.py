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

    pn = pn.replace('-', "")

    return pn.isdigit()

if __name__ == "__main__":
    import re
    
    phoneNumRegex = re.compile(r"\d{3}-\d{3}-\d{4}")
    mo = phoneNumRegex.search("My phone number is: 415-555-2241")
    print("Number Found: " + mo.group())

    phoneNumRegex = re.compile(r"(\d{3})-\d{3}-\d{4}")
    mo_area = phoneNumRegex.search("My phone number is: 415-555-2241")
    print("Number Found: " + mo_area.group())       #Group() and group(0) give the same thing
    print("Area Code: " + mo_area.group(1))         #Group(n) gives the nth capture

    areaPrefixRegex = re.compile(r"(\d{3})-(\d{3})-\d{4}")
    mo_area_prefix = areaPrefixRegex.search("My number is: 777-151-2289")
    areaCode, prefix = mo_area_prefix.groups()  #Groups() is a tuple and can be unpacked
    print("Area Code: ", areaCode)
    print("Prefix ", prefix)
    print("Phone number: ", mo_area_prefix.group())

    #Character Classes
    #\d = numeric digits 0-9
    #\D = any char not 0-9
    #\w = any letter, numeric digit or underscore
    #\W = any char not a letter, numeric digit or underscore
    #\s = any space, tab, or newline char
    #\S = any char not a space, tab, or newline char
    #[a-z] = only lowercase letters
    #[A-Z] = only uppercase letters