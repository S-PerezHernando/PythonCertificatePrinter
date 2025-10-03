import os
from config import *
from ParticipantClass import *
from pylatexenc.latexencode import unicode_to_latex
from distutils.dir_util import copy_tree
import shutil as sh
 
def LaTeXCompile(input_file):
    os.system(LaTeXCompiler + " " + input_file)
def GenFilename(str1,Participant_Name,Extension):
    return str1+'_'+Participant_Name+'.'+Extension
    
# Let's start by reading the participant list
participants,participantNumb = obtain_participants(ExcelFile)

print()
print('Assistants: {0}'.format(participantNumb))

# Let's start creating now the templates

with open(Template_Assistance, 'r') as file:
      Template_Assistance = file.read()
with open(Template_Contribution, 'r') as file:
      Template_Contribution = file.read()

if SaveTeX:
    os.system("mkdir "+TeXDir)
    OutDirTeX='../'+TeXDir

os.system("mkdir "+TempDir)
copy_tree(ImageDir, TempDir)
os.chdir(TempDir)
OutDirAssist='../'+OutputDir_Assistance
OutDirContrib='../'+OutputDir_Contribution
    
for i,p in enumerate(participants):
    # Replace the target string for the assistance certificate
    Assistance = Template_Assistance.replace('<NAME>',unicode_to_latex(p.fullname))
    # Now let's compile the LaTeX for it
    TeXfilename = GenFilename(Output_Assistance+'-'+str(i), NoSpaces(p.normfullname), 'tex')
    with open(TeXfilename, 'w') as file:
        file.write(Assistance)
    LaTeXCompile(TeXfilename)
    PDFfilename = GenFilename(Output_Assistance+'-'+str(i), NoSpaces(p.normfullname), 'pdf')
    sh.move(PDFfilename,OutDirAssist+'/'+PDFfilename)
    if SaveTeX:
        sh.move(TeXfilename,OutDirTeX+'/'+TeXfilename)

    # Now let's see if we have a contribution, If we do, let's create their certificate for that
    if participants[i].contribution != 'No':
        Contribution = Template_Contribution.replace('<NAME>', unicode_to_latex(p.fullname))
        Contribution = Contribution.replace('<CONTRIBUTION>', p.contribution)
        Contribution = Contribution.replace('<TITLE>', unicode_to_latex(p.title))
        TeXfilename = GenFilename(Output_Contribution+'-'+str(i)+'-'+NoSpaces(p.contribution), NoSpaces(p.normfullname), 'tex')
        with open(TeXfilename, 'w') as file:
            file.write(Contribution)
        LaTeXCompile(TeXfilename)
        PDFfilename=GenFilename(Output_Contribution+'-'+str(i)+'-'+NoSpaces(p.contribution), NoSpaces(p.normfullname), 'pdf')
        sh.move(PDFfilename,OutDirContrib+'/'+PDFfilename)
        if SaveTeX:
            sh.move(TeXfilename,OutDirTeX+'/'+TeXfilename)
            
os.chdir('..')
sh.rmtree(TempDir)
