# Notion PDF Automation
#### Video Demo: [Notion PDF Automation](https://youtu.be/AYmgxta8uK8)
#### Description:

## Overview:
In the first two semesters of my computer science degree, I manually copied the headings after each lecture and took screenshots of the slides to paste them into Notion. I didn't want to have a complete PDF in Notion so that I could insert notes in the middle. So I wanted to automate this, or at least automate it as much as possible.

For the final projekt of CS50 I have written a web application in Python with Flask that extracts and saves the slides as images for lecture slides. It also extracts the headings and uses the Notion API to create a Notion page and insert the headings on the page. The application runs in a Docker container on my Raspberry Pi.

## Files:
### app.py


### index.html


### Dockerfile


### requirements.txt
This file contains the packages required for the `app.py` file to run. The file `Dockerfile` defines that the `reqirements.txt` file is copied into the Docker container and the packages contained therein are installed.

### dockerinfo.txt
This file is actually only for me so that I know which command I can use to build and execute the Docker container. Also, in case I want to run the container on another system, so that the permissions for the folders are correct.





