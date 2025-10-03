import pandas as pd
import unidecode as uni

class participant:
    def __init__(self,name,surname,institution,contribution,title):
        if pd.isna(name):
            raise ValueError("The name must not be empty. Culprit:\n "
                             "  Surname:      {0} \n "
                             "  Institution:  {1} \n "
                             "  Contribution: {2} \n "
                             "  Title:        {3} \n "
                             .format(surname,institution,contribution,title))
        if pd.isna(surname):
            raise ValueError("The surname of {0} cannot be empty".format(name))
        if pd.isna(institution):
            raise ValueError("The institution of {0} cannot be empty".format(name))
        self.name = name
        self.surname = surname
        self.institution = institution
        self.contribution = contribution
        self.title = title
        self.fullname = self.name + ' ' + self.surname
        self.normname = uni.unidecode(self.name)
        self.normsurname = uni.unidecode(self.surname)
        self.normfullname = self.normname + ' ' + self.normsurname
    def who(self):
        if self.contribution == 'No':
            print("{0} {1}, from {2}, did not contribute".format(self.name,self.surname,self.institution))
            print("{0} {1}, from {2}, did not contribute".format(self.normname,self.normsurname,self.institution))
        else: 
            print("{0} {1}, from {2}, talked about {3} on a {4} presentation".format(self.name,self.surname,self.institution,self.title,self.contribution))

def obtain_participants(excel_file):
    df = pd.read_excel(excel_file)
    number_assistants = len(df.index)
    person = []
    for i in range(0,number_assistants):
        person.append(participant(df["Name"][i],df["Surname"][i],df["Institution"][i],df["Contribution?"][i],df["Title"][i]))
        person[i].who()
    del df
    return person,number_assistants
    
def NoSpaces(string):
    return ''.join(string.split())
