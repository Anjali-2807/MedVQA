import re

with open('pdf_builder/styles.py', 'r') as f:
    s = f.read()

s = s.replace("fontSize=8.2,\n        leading=11.2,", "fontSize=9,\n        leading=12.5,")
s = s.replace("fontSize=7,\n        leading=9,", "fontSize=7.5,\n        leading=9.5,")
s = s.replace("fontSize=7,\n        leading=9,\n        textColor=CHARCOAL,\n        alignment=TA_CENTER", "fontSize=7.5,\n        leading=9.5,\n        textColor=CHARCOAL,\n        alignment=TA_CENTER")

with open('pdf_builder/styles.py', 'w') as f:
    f.write(s)

print("Styles tuned to 9pt body text.")
