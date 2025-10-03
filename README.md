A simple code for generating automatic assistance (or contributions) certificates for scientific congresseses given an assistant list in a ```.xlsx``` file. 

The file ```config.py``` contains several variables that the user may modify. The default will take the participants from the ```Assistants.xlsx``` file and use the
LaTeX template files ```Certificate_Template_Assistance.tex``` and ```Certificate_Template_Contribution.tex``` to obtain a ```.pdf``` file with ```pdflatex```. It will use 
the images found given in ```ImagesDir``` too.

The prefix of the output pdf file can be set also in config.py (```Output_Assistance``` and ```Output_Contribution```) and the output directories (```OutputDir_Assistance```
and ```OutputDir_Contribution```). Finally, the ```.tex``` files can also be stored in a specific folder if needed. 
