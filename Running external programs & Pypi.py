# import subprocess
# subprocess.run(['calc.exe'])
# #subprocess.run(['echo', 'Hello World'])
#
# #Run a command & capture output
# import subprocess
# result = subprocess.run(["ping", "google.com"], capture_output = True, text = True)
# print(result.stdout)
# print(result.returncode)
#
# # Run a command thru the Shell
# import subprocess
# subprocess.run('dir', shell = True)
#
# import subprocess
# subprocess.run("echo hi" , shell = True)
#
# import subprocess
# subprocess.run('ping google.com', shell = True)

import requests
from bs4 import BeautifulSoup
url = 'https://powwow.store'
html = requests.get(url).text
soup = BeautifulSoup(html, "html.parser")
quotes = soup.find_all("span", class_="text")
for q in quotes:
    print(q.get_text())


